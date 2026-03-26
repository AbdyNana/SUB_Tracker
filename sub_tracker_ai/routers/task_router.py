from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from schemas.task_schemas import ParseTextRequest, TaskResponse, TaskUpdate
from services.llm_service import LLMService
from repositories.task_repository import TaskRepository
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api", tags=["tasks"])

llm_service = LLMService()
task_repo = TaskRepository()

@router.post("/parse-text", response_model=list[TaskResponse])
async def parse_text_endpoint(request: ParseTextRequest) -> list[TaskResponse]:
    try:
        tasks_create_data = llm_service.analyze_text(request.text, request.user_id)
        result = []
        for t in tasks_create_data:
            created_task_dict = task_repo.create_task(t.model_dump(mode='json'))
            result.append(TaskResponse(**created_task_dict))
        return result
    except ValueError as ve:
        logger.error(f"Value Error: {str(ve)}")
        raise HTTPException(status_code=400, detail=str(ve))
    except RuntimeError as re:
        logger.error(f"Runtime Error: {str(re)}")
        raise HTTPException(status_code=500, detail=str(re))
    except Exception as e:
        logger.error(f"Server Error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/process-audio", response_model=list[TaskResponse])
async def process_audio_endpoint(user_id: str = Form(...), file: UploadFile = File(...)):
    try:
        file_bytes = await file.read()
        mime_type = file.content_type or "audio/mpeg"
        tasks_create_data = llm_service.process_audio_prompt(file_bytes, mime_type, user_id)
        result = []
        for t in tasks_create_data:
            created_task_dict = task_repo.create_task(t.model_dump(mode='json'))
            result.append(TaskResponse(**created_task_dict))
        return result
    except ValueError as ve:
        logger.error(f"Audio Value Error: {str(ve)}")
        raise HTTPException(status_code=400, detail=str(ve))
    except RuntimeError as re:
        logger.error(f"Audio Runtime Error: {str(re)}")
        raise HTTPException(status_code=500, detail=str(re))
    except Exception as e:
        logger.error(f"Audio Server Error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/tasks/{user_id}", response_model=list[TaskResponse])
async def get_tasks_endpoint(user_id: str) -> list[TaskResponse]:
    try:
        tasks = task_repo.get_tasks(user_id)
        return [TaskResponse(**t) for t in tasks]
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except RuntimeError as re:
        raise HTTPException(status_code=500, detail=str(re))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.put("/tasks/{task_id}", response_model=TaskResponse)
async def update_task_endpoint(task_id: str, update_data: TaskUpdate) -> TaskResponse:
    try:
        update_dict = update_data.model_dump(exclude_unset=True, mode='json')
        if not update_dict:
            raise ValueError("No fields provided for update.")
        updated_task = task_repo.update_task(task_id, update_dict)
        return TaskResponse(**updated_task)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except RuntimeError as re:
        raise HTTPException(status_code=500, detail=str(re))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.delete("/tasks/{task_id}")
async def delete_task_endpoint(task_id: str):
    try:
        success = task_repo.delete_task(task_id)
        if not success:
            raise ValueError("Task not found.")
        return {"status": "success"}
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except RuntimeError as re:
        raise HTTPException(status_code=500, detail=str(re))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")
