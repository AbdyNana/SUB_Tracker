from supabase import create_client, Client
from config import SUPABASE_URL, SUPABASE_KEY
from postgrest.exceptions import APIError as PostgrestAPIError
import logging

logger = logging.getLogger(__name__)

class TaskRepository:
    def __init__(self) -> None:
        if SUPABASE_URL and SUPABASE_KEY:
            self.client: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
        else:
            self.client = None
            logger.warning("Supabase configuration is missing.")

    def create_task(self, task_data: dict) -> dict:
        if not self.client:
            raise RuntimeError("Supabase client is not configured.")
        try:
            response = self.client.table("tasks").insert(task_data).execute()
            if not getattr(response, 'data', None):
                raise ValueError("Failed to insert task.")
            return response.data[0]
        except PostgrestAPIError as e:
            logger.error(f"Supabase DB Error: {e.message}")
            raise ValueError(f"Database error: {e.message}")
        except Exception as e:
            if isinstance(e, RuntimeError):
                raise e
            logger.error(f"Unexpected error when creating task: {str(e)}")
            raise ValueError(f"Unexpected repository error: {str(e)}")

    def get_tasks(self, user_id: str) -> list[dict]:
        if not self.client:
            raise RuntimeError("Supabase client is not configured.")
        try:
            response = self.client.table("tasks").select("*").eq("user_id", user_id).order("start_time").execute()
            return response.data
        except PostgrestAPIError as e:
            logger.error(f"Supabase DB Error in get_tasks: {e.message}")
            raise ValueError(f"Database error: {e.message}")
        except Exception as e:
            if isinstance(e, RuntimeError):
                raise e
            logger.error(f"Unexpected error in get_tasks: {str(e)}")
            raise ValueError(f"Unexpected repository error: {str(e)}")

    def update_task(self, task_id: str, update_data: dict) -> dict:
        if not self.client:
            raise RuntimeError("Supabase client is not configured.")
        try:
            if update_data.get("start_time") and not isinstance(update_data["start_time"], str):
                update_data["start_time"] = update_data["start_time"].isoformat()
            if update_data.get("end_time") and not isinstance(update_data["end_time"], str):
                update_data["end_time"] = update_data["end_time"].isoformat()

            response = self.client.table("tasks").update(update_data).eq("id", task_id).execute()
            if not getattr(response, 'data', None):
                raise ValueError("Task not found or update failed.")
            return response.data[0]
        except PostgrestAPIError as e:
            logger.error(f"Supabase DB Error in update_task: {e.message}")
            raise ValueError(f"Database error: {e.message}")
        except Exception as e:
            if isinstance(e, RuntimeError):
                raise e
            logger.error(f"Unexpected error in update_task: {str(e)}")
            raise ValueError(f"Unexpected repository error: {str(e)}")

    def delete_task(self, task_id: str) -> bool:
        if not self.client:
            raise RuntimeError("Supabase client is not configured.")
        try:
            response = self.client.table("tasks").delete().eq("id", task_id).execute()
            if not getattr(response, 'data', None) or len(response.data) == 0:
                # We return False if no rows affected
                return False
            return True
        except PostgrestAPIError as e:
            logger.error(f"Supabase DB Error in delete_task: {e.message}")
            raise ValueError(f"Database error: {e.message}")
        except Exception as e:
            if isinstance(e, RuntimeError):
                raise e
            logger.error(f"Unexpected error in delete_task: {str(e)}")
            raise ValueError(f"Unexpected repository error: {str(e)}")
