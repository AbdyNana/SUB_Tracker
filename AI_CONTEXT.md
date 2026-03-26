# 🛑 SYSTEM INSTRUCTIONS FOR AI AGENTS (CRITICAL) 🛑

> **ВНИМАНИЕ:** В Dashboard ЗАПРЕЩЕНО использовать static HTML для задач. Карточки задач должны генерироваться динамически в `app.js` на основе данных из API.

**Роль ИИ:** Ты работаешь в команде хакатона над MVP проектом "Business Tracker". Твоя задача — помогать разработчику строго в рамках ЕГО ЗОНЫ ОТВЕТСТВЕННОСТИ, не ломая чужой код и архитектуру.

**СТРОГИЕ ПРАВИЛА ИЗОЛЯЦИИ (ЗАПРЕЩЕНО НАРУШАТЬ):**
1. **Frontend Web (`frontend_web`):** Только Vanilla JS, HTML, Tailwind CSS. ЗАПРЕЩЕНО лезть в `sub_tracker_ai`. НЕ МЕНЯЙ существующий дизайн без приказа.
2. **Mobile/Widget (`mobile_app`, `android_widget`):** Только Flutter (Dart) или Kotlin/Java. Один главный экран + микрофон/инпут. ЗАПРЕЩЕНО лезть в Web или Backend.
3. **Backend (`sub_tracker_ai`):** Только Python, FastAPI, Supabase.
4. **Data Flow:** Все запросы с UI идут ТОЛЬКО через REST API бэкенда. Прямые запросы к БД из фронтенда/мобилки запрещены.

---

# Project Architecture: Business Tracker
This document provides a high-level overview of the project's components and their interactions.

## 🏗️ System Overview
The project is an Executive Concierge & Business Tracker designed to manage tasks, schedules, and financial performance through multiple interfaces (Web, Mobile, Widget) with an AI-powered backend.

## 🛠️ Components
**3. sub_tracker_ai (Backend API)**
- Technology: Python + FastAPI
- Key Responsibilities: 
  - AI-powered text and voice parsing (`/api/parse-text`)
  - **NEW:** `POST /api/parse-audio` (Принимает аудиофайл, возвращает JSON задачи). Нужен для Мобилки.
  - **NEW:** `GET /tasks?date=YYYY-MM-DD` (Возвращает задачи на конкретную дату). Нужен для Веба и Виджетов.
  - Task management (CRUD), Database integration.
- Structure: `main.py`, `routers/`, `services/`, `repositories/`, `schemas/`.

**4. frontend_web (Web Interface) - MVP Specification**
- **Architecture:** Single Page Application (SPA), управляемая `app.js`.
- **UI Дизайн:** Используй предоставленные скриншоты как эталон (Blur-эффекты, тени, закругления, шрифты).
- **Экраны (View Switching):**
  1. **Dashboard View (`id="view-dashboard"`):** Слева — интерактивный календарь-сетка. Справа — список задач на сегодня (карточки). Снизу — ИИ-инпут.
  2. **Schedule View (`id="view-schedule"`):** Вертикальный таймлайн (Schedule) с почасовой разметкой. Синяя линия показывает текущее время. Справа — карточка "Daily Briefing". Снизу — индикатор активного микрофона.
- **Rules:** Переключение экранов только через левый сайдбар.

**5. mobile_app & Widgets - MVP Specification**
- **Mobile App (`mobile_app`):**
  - **Дизайн:** Максимально минималистичный, как на скрине ("Daily Focus"). ОДИН экран.
  - **UI Элементы:** Крупная дата сверху, ОГРОМНАЯ кнопка микрофона (Push-to-Talk) по центру, текстовый инпут и список задач внизу.
  - **Логика:** При нажатии микрофона — запись звука и отправка на `/api/parse-audio`. Список задач обновляется из `/api/tasks`.

- **Widgets (Android/iOS/Desktop):**
  - **Дизайн:** Прозрачные карточки, крупный шрифт. Показывают ТОЛЬКО ближайшие 1-3 задачи на сегодня.
  - **Функционал:** Синхронизация с API раз в 30 минут. Никакого ввода, только отображение.

## 📂 Core Project Documents
- `prd.md`: Product Requirements.
- `PROJECT_BOARD.md`: Task tracking.
- `database_mvp_setup.sql`: Database schema.
- `BACKEND_STATUS.md`: API documentation.

## 🔄 Data Flow
1. **Capture:** User inputs text/voice via Web or Mobile.
2. **Processing:** Backend receives input, parses via AI, extracts structured data.
3. **Storage:** Data saved to Supabase.
4. **Sync:** UI components refresh to display updates.
