from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    cost: float
    margin: float

class ProductResponse(BaseModel):
    id: int
    name: str
    cost: float
    margin: float
    final_price: float

    class Config:
        orm_mode = True