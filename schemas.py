from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    username: str
    email: str

class UserProfile(BaseModel):
    weight: float
    height: float
    age: int
    gender: str
    activity_level: str

    class Config:
        from_attributes = True



class FoodInput(BaseModel):
    name: str
    portion: Optional[float] = 1.0

    class Config:
        from_attributes = True


      
      
# from pydantic import BaseModel

# class UserCreate(BaseModel):
#     username: str
#     email: str

# class UserProfile(BaseModel):
#     weight: float
#     height: float
#     age: int
#     gender: str
#     activity_level: str

# class FoodInput(BaseModel):
#     name: str
#     portion: float = 1.0
