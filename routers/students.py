from database import get_db
from fastapi import APIRouter, Depends, HTTPException, Request, status
from schemas.students import CreateStudent, StudentResponse, UpdateStudent
from services.ressponse import create_response
from services.students import (
    create_student,
    get_student_by_id,
    get_students,
    update_student,
)
from sqlalchemy.orm import Session

router = APIRouter(
    prefix='/students'
)

@router.get('')
def get_student(request:Request,db:Session = Depends(get_db)):
    students = get_students(db) 
    student_response = [StudentResponse.model_validate(student) for student in students ]
    return create_response(
        request,
        status.HTTP_200_OK,
        'Lấy thông tin thành công',
        student_response
    )

@router.post('',status_code=status.HTTP_201_CREATED)
def create_student_func(request:Request,student:CreateStudent,db:Session = Depends(get_db)):
    new_student = create_student(student,db)
    if new_student == 'None':
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                'message':"Lớp học không tồn tại trong CSDL",
                'error':"ERR CLASS 01"
            }
        )
    if new_student == 'duplicate':
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                'message':"Mã sinh viên đã tồn tại",
                'error':'ERR STUDENT 01'
            }
        )
    new_student_re = StudentResponse.model_validate(new_student)
    return create_response(
        request,
        status.HTTP_201_CREATED,
        'Thêm mới sinh viên thành công',
        new_student_re
    )

@router.put('/{id}')
def update_student_func(request:Request,id:int,student:UpdateStudent,db:Session = Depends(get_db)):
    db_student = update_student(id,student,db)
    if db_student == 'student is not found':
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                'message':"Student not found",
                'error':"ERR STUDENT 02"
            }
        )
    db_student_re = StudentResponse.model_validate(db_student)
    return create_response(
        request,
        status.HTTP_200_OK,
        'Cập nhật thông tin thành công',
        db_student_re
    )

@router.get('/{id}')
def get_student_by_id_func(request:Request,id:int,db:Session = Depends(get_db)):
    search = get_student_by_id(id,db)
    if search == 'not student':
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                'message':"Student not found",
                'error':"ERR STUDENT 02"
            }
        )
    search_re = StudentResponse.model_validate(search)
    return create_response(
        request,
        status.HTTP_200_OK,
        'Lấy sinh viên thành công',
        search_re
    )