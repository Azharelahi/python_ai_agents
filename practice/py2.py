from pydantic import BaseModel, Field, ValidationError

class StudentRecord(BaseModel):
    student_id: int
    name: str
    attendance_rate: float = Field(ge=0.0, le=100.0)
    is_active: bool = True
    courses: list[str]

raw_data = {
    "student_id": "1042",
    "name": "Ali",
    "attendance_rate": 88,
    "courses": ["Python", "Data Science"]
}

student = StudentRecord(**raw_data)

print("Validated Object:", student)
print("Converted ID type:", type(student.student_id))
print("Converted Rate:", student.attendance_rate)

print("-" * 40)

bad_data = {
    "student_id": "not-a-number",
    "name": "Sara",
    "attendance_rate": 115.0,
    "courses": "Math"
}

try:
    StudentRecord(**bad_data)
except ValidationError as e:
    print("Validation Failed!")
    print(e)
