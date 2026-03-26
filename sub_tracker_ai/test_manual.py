import asyncio
import json
from services.llm_service import LLMService

async def main():
    service = LLMService()
    test_phrase = "Завтра после обеда закинуть 40 тысяч сомов за аренду, и потом каждый понедельник с 10 до 12 тренировка"
    
    print("="*50)
    print("MULTI-TASK MOCK TEST: Инициация парсинга через LLMService (Gemini API)")
    print(f"Входная фраза: '{test_phrase}'")
    print("="*50)
    
    try:
        # User ID fake
        tasks = service.analyze_text(test_phrase, "test-user-1234")
        
        print(f"\nУспех! Сгенерировано задач: {len(tasks)}")
        for idx, task in enumerate(tasks):
            print(f"\n--- Задача {idx + 1} ---")
            print(json.dumps(task.model_dump(), indent=2, ensure_ascii=False, default=str))
        
    except Exception as e:
        print(f"\nОшибка во время выполнения теста: {e}")

if __name__ == "__main__":
    asyncio.run(main())
