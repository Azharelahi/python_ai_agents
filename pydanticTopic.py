from pydantic import BaseModel,EmailStr

class User (BaseModel):
    id: int
    name: str
    email: Str

user = User(id=1, name="Azhar Elahi", email="azharelahi321@gmail.com")
print(user.name)