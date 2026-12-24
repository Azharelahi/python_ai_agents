from pydantic import BaseModel, EmailStr, field_validator

class User(BaseModel):
    id: int
    name: str
    email: EmailStr

    @field_validator('id')
    @classmethod
    def id_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('id must be a positive integer')
        return v
user = User(id=1, name="Azhar Elahi", email="azharelahi@gmail.com")
print(user)