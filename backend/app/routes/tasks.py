from fastapi import APIRouter, Depends
from app.models.task_model import Task
from app.services.firestore_service import add_task_to_firestore, get_all_tasks
from app.services.n8n_service import send_email_via_n8n
from app.dependencies.auth import get_current_user

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/new")
async def create_task(task: Task, user=Depends(get_current_user)):
    task_data = task.dict()
    task_data["createdBy"] = user["email"]

    result = add_task_to_firestore(task_data)
    
    assigned_to = task_data["assignedTo"]

    if isinstance(assigned_to, str):
        assigned_to = [assigned_to]

    for email in assigned_to:
        email_data = {
            "to": email,
            "subject": f"New Task Assigned: {task_data['title']}",
            "message": f"""
            Hi {email},

            You’ve been assigned a new task by {user['email']}:
            - Title: {task_data['title']}
            - Deadline: {task_data['deadline']}
            - Location: {task_data['location']}

            Please check your calendar for updates.
            """
        }

        send_email_via_n8n(
            to=email_data["to"],
            subject=email_data["subject"],
            message=email_data["message"]
        )

    return {"message": "✅ Task created successfully and email sent!", "data": result}


@router.get("/")
async def fetch_tasks():
    """Fetch all tasks from Firestore"""
    return {"tasks": get_all_tasks()}
