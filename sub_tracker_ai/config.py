import os
from pathlib import Path
from dotenv import load_dotenv

# 1. Вычисляем АБСОЛЮТНЫЙ путь к файлу .env
BASE_DIR = Path(__file__).resolve().parent
env_path = BASE_DIR / ".env"

# 2. Жестко заставляем Python прочитать именно этот файл
load_dotenv(dotenv_path=env_path)

# 3. Теперь безопасно читаем ключи
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError(f"CRITICAL: .env file is missing or keys are not set! Path checked: {env_path}")
if not GEMINI_API_KEY:
    raise ValueError(f"CRITICAL: .env file is missing or GEMINI_API_KEY is not set! Path checked: {env_path}")
