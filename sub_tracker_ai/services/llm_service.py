from google import genai
from google.genai import types
from pydantic import BaseModel, Field
from config import GEMINI_API_KEY
from schemas.task_schemas import TaskCreate
from datetime import datetime, timezone, timedelta
from services.scraper_service import search_phone_number
import json
import logging

logger = logging.getLogger(__name__)

# Basic UTC+6 fallback tz
UTC_PLUS_6 = timezone(timedelta(hours=6))

# Helper schema to force strict JSON typing from Gemini
class GenTaskSchema(BaseModel):
    title: str
    start_time: str | None
    end_time: str | None
    is_recurring: bool
    rrule: str | None
    action_link: str | None

class TaskExtractionResult(BaseModel):
    transcript: str = Field(description="Полная и точная текстовая расшифровка пользовательского ввода или аудиосообщения")
    tasks: list[GenTaskSchema]

class LLMService:
    def __init__(self) -> None:
        if GEMINI_API_KEY:
            self.client = genai.Client(api_key=GEMINI_API_KEY)
        else:
            self.client = None
            logger.warning("Gemini API key not configured")

    def _get_system_prompt(self) -> str:
        current_time_str = datetime.now(UTC_PLUS_6).strftime("%Y-%m-%d %H:%M:%S")
        return f"""
Ты умный календарный ассистент. Твоя временная зона — UTC+6 (Азия/Бишкек).
КРАЙНЕ ВАЖНО: Сегодня {current_time_str}, время UTC+6. Все вычисления дат делай строго относительно этого момента!

ПРАВИЛО ТРАНСКРИПЦИИ: Если на вход поступает аудиофайл, ты ОБЯЗАН сначала сделать точную транскрипцию всего услышанного текста и записать её в поле `transcript`, а затем извлекать из нее задачи в массив `tasks`. Если поступает текст, просто скопируй его в `transcript` с исправлением опечаток.

Поля для извлечения КАЖДОЙ задачи:
- title: string (название задачи/события)
- start_time: ISO 8601 string в формате UTC (учитывая, что входные данные в UTC+6).
- end_time: ISO 8601 string в формате UTC (если применимо, иначе null).
- is_recurring: boolean
- rrule: string (если is_recurring=true, сгенерируй строго валидный RFC 5545 RRULE паттерн, например FREQ=WEEKLY;BYDAY=MO. Если задача разовая, верни null)
- action_link: string (ПРАВИЛО БРОНИРОВАНИЯ: Если задача подразумевает встречу или бронирование в заведении (кафе, ресторан, парикмахерская), сгенерируй WhatsApp ссылку формата 'https://wa.me/996555000000?text=Здравствуйте...', иначе null)

ТЕКУЩЕЕ ВРЕМЯ ДЛЯ ОТСЧЕТА (UTC+6): {current_time_str}
"""

    def _parse_response_to_tasks(self, content: str, user_id: str) -> list[TaskCreate]:
        if not content:
            raise ValueError("Gemini returned empty response")
            
        data = json.loads(content)
        tasks_data = data.get("tasks", [])
        transcript = data.get("transcript", "")
        
        result = []
        for t in tasks_data:
            action_link = t.get("action_link")
            title = t.get("title", "New Task")
            
            # Scraper logic overriding default wa.me numbers
            if action_link and 'wa.me' in action_link:
                found_number = search_phone_number(title)
                if found_number:
                    import re
                    action_link = re.sub(r'https://wa\.me/\d+', f'https://wa.me/{found_number}', action_link)

            result.append(TaskCreate(
                user_id=user_id,
                raw_text=transcript,
                title=title,
                start_time=t.get("start_time"),
                end_time=t.get("end_time"),
                is_recurring=t.get("is_recurring", False),
                rrule=t.get("rrule"),
                status="pending",
                action_link=action_link
            ))
        return result

    def analyze_text(self, text: str, user_id: str) -> list[TaskCreate]:
        """
        Analyzes natural language text and extracts an array of TaskCreate objects.
        """
        if not self.client:
            raise RuntimeError("Gemini API is missing, cannot parse text.")

        system_prompt = self._get_system_prompt()
        full_prompt = f"{system_prompt}\n\nПользовательский ввод: {text}"

        try:
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=full_prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=TaskExtractionResult,
                    temperature=0
                )
            )
            if response.usage_metadata:
                logger.info(f"💰 [AI USAGE]: Input Tokens: {response.usage_metadata.prompt_token_count} | Output Tokens: {response.usage_metadata.candidates_token_count} | Total: {response.usage_metadata.total_token_count}")
            return self._parse_response_to_tasks(response.text, user_id)
        except json.JSONDecodeError as e:
            logger.error(f"Failed to decode Gemini JSON: {str(e)}\nResponse was: {response.text if 'response' in locals() else 'None'}")
            raise ValueError("Failed to parse Gemini response format.")
        except Exception as e:
            logger.error(f"Gemini execution error: {str(e)}")
            raise RuntimeError(f"LLM execution failed: {str(e)}")

    def process_audio_prompt(self, file_bytes: bytes, mime_type: str, user_id: str) -> list[TaskCreate]:
        """
        Analyzes audio via Gemini Native Audio processing and extracts an array of TaskCreate objects.
        """
        if not self.client:
            raise RuntimeError("Gemini API is missing, cannot parse audio.")

        # Sanitize MIME type for Gemini native audio support
        if not mime_type or mime_type == "application/octet-stream":
            mime_type = "audio/ogg"
        elif mime_type in ["application/ogg", "video/ogg"]:
            mime_type = "audio/ogg"

        system_prompt = self._get_system_prompt()

        try:
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=[
                    system_prompt,
                    types.Part.from_bytes(data=file_bytes, mime_type=mime_type),
                    "Пожалуйста, прослушай это аудио и извлеки из него все задачи."
                ],
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=TaskExtractionResult,
                    temperature=0
                )
            )
            if response.usage_metadata:
                logger.info(f"💰 [AI USAGE]: Input Tokens: {response.usage_metadata.prompt_token_count} | Output Tokens: {response.usage_metadata.candidates_token_count} | Total: {response.usage_metadata.total_token_count}")
            return self._parse_response_to_tasks(response.text, user_id)
        except json.JSONDecodeError as e:
            logger.error(f"Failed to decode Gemini JSON from audio: {str(e)}")
            raise ValueError("Failed to parse Gemini response format from audio.")
        except Exception as e:
            logger.error(f"Gemini audio execution error: {str(e)}")
            raise RuntimeError(f"LLM audio execution failed: {str(e)}")
