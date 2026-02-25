from pydantic import BaseModel

class CompCreate(BaseModel):
    name:str
    description:str | None=None
    price: int

class CompResponse(CompCreate):
    id:int

    class Config:
        from_attributes=True
