from database import Base
from sqlalchemy import String, Integer, Boolean , Column

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key= True, index= True)
    title = Column(String)
    description = Column(String)
    completed = Column(Boolean, default= False)
    priority = Column(String)
