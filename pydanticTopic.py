from pydantic import BaseModel,EmailStr

class User (BaseModel):
    id: int
    name: str
    email: EmailStr

user = User(id=1, name="Azhar Elahi", email="azharelahi@gmail.com")
print(user.name)