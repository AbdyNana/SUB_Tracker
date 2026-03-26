import React, { useState, useEffect } from 'react';
import {
    format, addMonths, subMonths, startOfMonth, endOfMonth,
    eachDayOfInterval, isSameMonth, isToday, startOfWeek, endOfWeek, parseISO
} from 'date-fns';
import { ChevronLeft, ChevronRight, Calendar as CalendarIcon } from 'lucide-react';
import { supabase } from '../lib/supabase';

interface Task {
    id: string;
    title: string;
    start_time: string | null;
    // Other fields...
}

export function Calendar() {
    const [currentDate, setCurrentDate] = useState(new Date());
    const [tasks, setTasks] = useState<Task[]>([]);

    useEffect(() => {
        // Listen for realtime text inserts
        const channel = supabase.channel('schema-db-changes')
            .on(
                'postgres_changes',
                {
                    event: '*',
                    schema: 'public',
                    table: 'tasks',
                },
                (payload) => {
                    console.log('Realtime task update:', payload);
                    fetchTasks(); // naive reload
                }
            )
            .subscribe();

        fetchTasks();

        return () => {
            supabase.removeChannel(channel);
        };
    }, [currentDate]);

    const fetchTasks = async () => {
        // In prod: filter by date range
        const { data } = await supabase.from('tasks').select('*');
        if (data) setTasks(data);
    };

    const nextMonth = () => setCurrentDate(addMonths(currentDate, 1));
    const prevMonth = () => setCurrentDate(subMonths(currentDate, 1));

    const monthStart = startOfMonth(currentDate);
    const monthEnd = endOfMonth(monthStart);
    const startDate = startOfWeek(monthStart, { weekStartsOn: 1 });
    const endDate = endOfWeek(monthEnd, { weekStartsOn: 1 });
    const dateFormat = "d";
    const days = eachDayOfInterval({ start: startDate, end: endDate });
    const weekDays = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];

    return (
        <div className="glass-panel" style={{ padding: '24px', maxWidth: '800px', margin: '0 auto', width: '100%' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '24px' }}>
                <h2 style={{ fontSize: '1.5rem', fontWeight: 600, display: 'flex', alignItems: 'center', gap: '8px' }}>
                    <CalendarIcon className="text-gradient" size={28} />
                    {format(currentDate, "MMMM yyyy")}
                </h2>
                <div style={{ display: 'flex', gap: '8px' }}>
                    <button className="ghost-button" onClick={prevMonth}><ChevronLeft size={20} /></button>
                    <button className="ghost-button" onClick={nextMonth}><ChevronRight size={20} /></button>
                </div>
            </div>

            <div className="calendar-grid">
                {weekDays.map(day => (
                    <div key={day} className="calendar-day-header">{day}</div>
                ))}

                {days.map((day, i) => {
                    const isCurrentMonth = isSameMonth(day, monthStart);
                    const isCurDay = isToday(day);

                    const hasTask = tasks.some(t => t.start_time && format(parseISO(t.start_time), 'yyyy-MM-dd') === format(day, 'yyyy-MM-dd'));

                    return (
                        <div
                            key={i}
                            className={`calendar-cell ${!isCurrentMonth ? 'other-month' : ''} ${isCurDay ? 'today' : ''}`}
                        >
                            <span className="calendar-date-number">{format(day, dateFormat)}</span>
                            {hasTask && <div className="task-dot"></div>}
                        </div>
                    );
                })}
            </div>
        </div>
    );
}
