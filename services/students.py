from models.classrooms import ClassroomModel
from models.students import StudentModel
from schemas.students import CreateStudent, UpdateStudent
from sqlalchemy.orm import Session


def get_students(db:Session):
    return db.query(StudentModel).all()

def get_student_by_id(id:int,db:Session):
    db_student = db.query(StudentModel).filter(StudentModel.id == id).first()
    if not db_student:
        return 'not student'
    return db_student

def create_student(student:CreateStudent,db:Session):
    classroom = db.query(ClassroomModel).filter(ClassroomModel.id == student.class_id).first()
    if not classroom:
        return 'None'
    students = db.query(StudentModel).filter(StudentModel.student_code == student.student_code).first()
    if students:
        return 'duplicate'
    new_student = StudentModel(**student.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

def update_student(id:int, student:UpdateStudent,db:Session):
    db_student = db.query(StudentModel).filter(StudentModel.id == id).first()
    if not db_student:
        return 'student is not found'
    studented = student.model_dump(exclude_unset=True)
    for key , value in studented.items():
        setattr(db_student,key,value)
    db.commit() 
    db.refresh(db_student)
    return db_student