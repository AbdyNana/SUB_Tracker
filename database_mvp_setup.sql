-- SUB_Tracker MVP Database Setup Script
-- ИСПОЛЬЗОВАТЬ ТОЛЬКО ДЛЯ HACKATHON / MVP (Снижает безопасность в обмен на скорость)

-- 1. Создаем таблицу tasks, если она еще не существует
CREATE TABLE IF NOT EXISTS public.tasks (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id TEXT NOT NULL,         -- Relaxed from UUID to TEXT
    raw_text TEXT,
    title TEXT NOT NULL,
    start_time TIMESTAMPTZ,
    end_time TIMESTAMPTZ,
    is_recurring BOOLEAN DEFAULT FALSE,
    rrule TEXT,
    status TEXT DEFAULT 'pending',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 2. Удаляем жесткую привязку (Foreign Key) к таблице auth.users
-- Это позволяет передавать любые произвольные строки (например, "test_user_1") в поле user_id.
ALTER TABLE public.tasks 
DROP CONSTRAINT IF EXISTS tasks_user_id_fkey;

-- 3. Принудительно отключаем RLS (Row Level Security)
-- Это разрешает чтение и запись с Anon-ключом без необходимости передавать JWT-токен валидного пользователя Supabase Auth.
ALTER TABLE public.tasks DISABLE ROW LEVEL SECURITY;

-- 4. Удаляем политики (если они были), чтобы они не конфликтовали
DROP POLICY IF EXISTS "Users can view their own tasks" ON public.tasks;
DROP POLICY IF EXISTS "Users can insert their own tasks" ON public.tasks;
DROP POLICY IF EXISTS "Users can update their own tasks" ON public.tasks;

-- ГОВОРИМ СИСТЕМЕ, ЧТО ТЕПЕРЬ ВСЕ МОГУТ ДЕЛАТЬ ВСЕ (Hackathon Mode)
-- На самом деле, DISABLE ROW LEVEL SECURITY уже пускает всех анонимов, но для страховки:
-- CREATE POLICY "Allow absolute access for MVP" ON public.tasks FOR ALL USING (true) WITH CHECK (true);

-- 5. Добавляем колонку для WhatsApp ссылок
ALTER TABLE public.tasks ADD COLUMN IF NOT EXISTS action_link TEXT;

