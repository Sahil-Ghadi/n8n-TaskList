from config  import db

def add_task_to_firestore(task_data: dict):
    assigned = task_data.get("assignedTo")
    if isinstance(assigned, str):
        task_data["assignedTo"] = [assigned]
    ref = db.collection("tasks").add(task_data)
    return {"id": ref[1].id, "status": "Task added"}

def get_all_tasks():
    docs = db.collection("tasks").stream()
    return [{**doc.to_dict(), "id": doc.id} for doc in docs]
