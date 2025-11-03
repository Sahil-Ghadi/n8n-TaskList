const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function createTask(taskData, token) {
  const response = await fetch(`http://127.0.0.1:8000/tasks/new`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`,
    },
    body: JSON.stringify(taskData),
  });

  if (!response.ok) {
    throw new Error('Failed to create task');
  }

  return response.json();
}

export async function getAllTasks() {
  const response = await fetch(`http://127.0.0.1:8000/tasks/`);

  if (!response.ok) {
    throw new Error('Failed to fetch tasks');
  }

  return response.json();
}
