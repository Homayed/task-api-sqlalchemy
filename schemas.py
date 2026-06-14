from pydantic import BaseModel, ConfigDict

class TaskCreate(BaseModel):
    title:str
    description:str
    completed:bool = False
    priority:str

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    completed: bool
    priority: str
    model_config =  ConfigDict(from_attributes= True)