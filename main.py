from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Talabalar REST API — Zayniddinova Feruza",
    description="REST API bo‘yicha 4-amaliy mashg‘ulot (1_2KIDT)",
    version="2.0.0"
)

class StudentCreate(BaseModel):
    name: str
    group: str
    email: str

class Student(StudentCreate):
    id: int

students = [
    {"id": 1, "name": "Ali Valiyev", "group": "1-1", "email": "ali@example.com"},
    {"id": 2, "name": "Madina Karimova", "group": "1-2", "email": "madina@example.com"},
    {"id": 3, "name": "Zayniddinova Feruza", "group": "1_2KIDT", "email": "feruza@example.com"}
]

@app.get("/students")
def get_students():
    return students

@app.get("/students/count")
def student_count():
    return {"count": len(students)}

@app.get("/students/group/{group_name}")
def by_group(group_name: str):
    return [s for s in students if s["group"] == group_name]

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            return s
    raise HTTPException(status_code=404, detail="Talaba topilmadi")

@app.post("/students", status_code=201)
def create_student(student: StudentCreate):
    new_id = max([s["id"] for s in students], default=0) + 1
    new_student = {"id": new_id, **student.model_dump()}
    students.append(new_student)
    return new_student

@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentCreate):
    for s in students:
        if s["id"] == student_id:
            s["name"] = student.name
            s["group"] = student.group
            s["email"] = student.email
            return s
    raise HTTPException(status_code=404, detail="Talaba topilmadi")

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for i, s in enumerate(students):
        if s["id"] == student_id:
            deleted = students.pop(i)
            return {"message": "Talaba o‘chirildi", "student": deleted}
    raise HTTPException(status_code=404, detail="Talaba topilmadi")
