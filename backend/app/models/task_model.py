from pydantic import BaseModel
from typing import List, Union, Optional

class Task(BaseModel):
    title: str
    assignedTo: Union[str, List[str]]
    deadline: str
    location: str
    createdBy: Optional[str] = None
