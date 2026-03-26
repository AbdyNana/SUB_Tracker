class CalendarApp {
    constructor() {
        this.state = { tasks: [], currentView: 'view-dashboard', selectedDay: 8 };
        this.elements = {};
        this.apiUrl = 'http://127.0.0.1:8000';
    }

    init() {
        this.cacheDOM();
        this.initCalendar();
        this.bindNavEvents();
        this.fetchTasks();
        this.switchView('view-dashboard');
    }

    cacheDOM() {
        this.elements.inputFields = document.querySelectorAll('[id^="ai-input"]');
        this.elements.tasksList = document.getElementById('tasks-list');
        this.elements.scheduleTasksList = document.getElementById('schedule-tasks-list');
        this.elements.tasksCountEl = document.querySelector('#tasks-container p');
    }

    initCalendar() {
        const grid = document.getElementById('calendar-days-grid');
        if (!grid) return;
        this.elements.dayCells = Array.from(grid.querySelectorAll(':scope > div'));
    }

    async fetchTasks() {
        try {
            const res = await fetch(`${this.apiUrl}/api/tasks/test_founder`);
            if (!res.ok) throw new Error('Failed to fetch tasks');
            this.state.tasks = await res.json() || [];
            this.renderTasks();
        } catch (err) {
            console.error('[App] fetch error:', err);
        }
    }

    renderTasks() {
        if (!this.elements.tasksList) return;
        this.elements.tasksList.innerHTML = '';
        if (this.elements.scheduleTasksList) this.elements.scheduleTasksList.innerHTML = '';

        this.state.tasks.forEach(task => {
            const dashCard = document.createElement('div');
            dashCard.className = 'bg-white p-5 rounded-3xl shadow-sm border border-indigo-50 hover:shadow-md transition-all cursor-pointer group';
            const timeStr = task.start_time ? new Date(task.start_time).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : 'Today';
            dashCard.innerHTML = `<h4 class="font-bold text-indigo-primary text-sm">${task.title}</h4>`;
            this.elements.tasksList.appendChild(dashCard);
        });
    }

    bindNavEvents() {
        // AI command binding
        this.elements.inputFields.forEach(input => {
            input.addEventListener('keypress', e => {
                if (e.key === 'Enter') this.handleAICommand(input);
            });
        });

        // Sidebar Navigation Binding (AS REQUESTED)
        const sideDash = document.getElementById('side-dashboard');
        const sideSchedule = document.getElementById('side-schedule');
        const sideDashPulse = document.getElementById('side-dashboard-pulse');

        if (sideDash) sideDash.onclick = () => this.switchView('view-dashboard');
        if (sideSchedule) sideSchedule.onclick = () => this.switchView('view-schedule');
        if (sideDashPulse) sideDashPulse.onclick = () => this.switchView('view-dashboard');
    }

    switchView(viewId) {
        console.log('[App] switching to:', viewId);
        document.querySelectorAll('.view-section').forEach(s => s.classList.add('hidden'));
        const target = document.getElementById(viewId);
        if (target) target.classList.remove('hidden');
        this.state.currentView = viewId;
    }

    async handleAICommand(input) {
        const command = input.value.trim();
        if (!command) return;
        input.disabled = true;
        try {
            await fetch(`${this.apiUrl}/api/parse-text`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text: command, user_id: 'test_founder' })
            });
            input.value = '';
            await this.fetchTasks();
        } catch (err) {
            console.error('[App] AI error:', err);
        } finally {
            input.disabled = false;
        }
    }
}

document.addEventListener('DOMContentLoaded', () => {
    window.app = new CalendarApp();
    window.app.init();
});
