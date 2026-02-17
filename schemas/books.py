from pydantic import BaseModel, ConfigDict, Field

class SBookAdd(BaseModel):
    model_config = ConfigDict(from_attributes=True) 
    title: str
    author: str
    year: int
    pages: int = Field(gt=10)
    is_read: bool = False
    
      
class SBook(SBookAdd):
    id: int 
