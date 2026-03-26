# 🚀 SUB_Tracker MVP: Backend Status Report

**Last Updated:** 2026-03-25
**Timezone Reference:** UTC+6 (Asia/Bishkek)

This document provides a comprehensive overview of the current backend architecture, implemented features, and the database state for the SUB_Tracker MVP. It serves as a guide for frontend developers and team members to integrate with the API.

---

## 1. 🏗 Current Architecture

The backend is built with a focus on speed, reliability, and modern AI capabilities:
- **Framework:** **FastAPI** (Python 3.10+), providing high performance and auto-generated Swagger UI docs (`/docs`).
- **AI Engine:** **Google Gemini 2.5 Flash** via the new `google-genai` SDK.
- **Audio Processing:** We utilize **Native Gemini Audio** processing. This eliminates the need for expensive third-party STT (Speech-to-Text) services like Whisper, saving budget and reducing latency.
- **Timezone Awareness:** The AI is strictly prompted to use **UTC+6 (Asia/Bishkek)** as the absolute reference for all relative date calculations (e.g., "завтра после обеда").
- **Database:** **Supabase** (PostgreSQL) integrated via the `supabase-py` client.

---

## 2. 🔌 Implemented Endpoints

The API is fully functional for task creation. Both endpoints support **Multi-Task Extraction**, meaning a single request can generate an array of multiple tasks (e.g., "Купить хлеб и завтра сходить на йогу" -> 2 tasks).

### `POST /api/process-audio` (✨ Killer Feature)
- **Description:** Receives a raw audio file (voice message), sanitizes the MIME type, and passes it directly to Gemini for native transcription and task extraction.
- **Inputs (Form-Data):**
  - `user_id` (string): Identifier of the user (e.g., "user_123").
  - `file` (UploadFile): The audio file (Telegram `.ogg`, `.mp3`, `.wav`, etc.).
- **Logic:** Automatically maps `application/ogg` to `audio/ogg` to prevent Gemini 400 errors.
- **Returns:** JSON Array of created `TaskResponse` objects.

### `POST /api/parse-text`
- **Description:** Receives natural language text and extracts structured tasks.
- **Inputs (JSON):**
  ```json
  {
    "user_id": "user_123",
    "text": "Каждый понедельник в 10 утра планерка, а завтра закинуть аренду"
  }
  ```
- **Returns:** JSON Array of created `TaskResponse` objects.

---

## 3. 📦 Data Schema (Expected Response)

When tasks are successfully extracted and saved, the frontend will receive an array of objects looking exactly like this:

```json
[
  {
    "id": "e8d641d4-89ac-4028-a28d-19df5156a6da",
    "user_id": "test_user_1",
    "raw_text": "Каждый понедельник в 10 утра планерка, а завтра закинуть аренду",
    "title": "Планерка",
    "start_time": "2026-03-30T04:00:00Z",
    "end_time": null,
    "is_recurring": true,
    "rrule": "FREQ=WEEKLY;BYDAY=MO",
    "status": "pending"
  },
  {
    "id": "50c3bb2f-2d3b-46cb-8ce7-c8211db3e84a",
    "user_id": "test_user_1",
    "raw_text": "Каждый понедельник в 10 утра планерка, а завтра закинуть аренду",
    "title": "Закинуть аренду",
    "start_time": "2026-03-26T12:00:00Z",
    "end_time": null,
    "is_recurring": false,
    "rrule": null,
    "status": "pending"
  }
]
```
*(Note: All dates are returned in strict ISO 8601 UTC format (`Z`), but they are already adjusted based on the user's UTC+6 timezone.)*

---

## 4. 🗄 Database State (Supabase MVP Mode)

To ensure maximum flexibility during the hackathon and MVP testing phase, the database has been heavily relaxed:
- **No RLS:** Row Level Security (RLS) is explicitly **DISABLED**.
- **No strict UUIDs:** The `user_id` field in the `tasks` table is now a standard `TEXT` column (not a Foreign Key to `auth.users`). You can pass arbitrary strings (e.g., `"front_test_user_99"`) without throwing 500 errors.
- **Error Handling:** Database constraint failures are gracefully caught by the repository and returned to the client as **HTTP 400 Bad Request** instead of crashing the Uvicorn server (HTTP 500).

---

## 5. 🚀 Next Steps (Upcoming Sprint)

The foundational AI extraction and persistence layers are 100% complete. Our next priorities:
1. **Develop Read Endpoints:** Implement `GET /api/tasks` to fetch lists of tasks for rendering the Calendar UI.
2. **Develop Mutation Endpoints:** Implement `PUT /api/tasks/{id}` and `DELETE /api/tasks/{id}` for status updates and deletions.
3. **Frontend Integration:** Wire the Android native audio widget and React Calendar to these functional endpoints.
