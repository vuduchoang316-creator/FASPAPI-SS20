from database import Base
from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship


class StudentModel(Base):
    __tablename__ = 'students'
    id = Column(Integer,primary_key=True,autoincrement=True)
    student_code = Column(String(20),unique=True,nullable=False)
    full_name = Column(String(50),nullable=False)
    email = Column(String(50),nullable=False)
    age = Column(Integer,nullable=False)
    gender = Column(String(20),nullable=False)
    class_id = Column(Integer,ForeignKey('classrooms.id'))

    classroom = relationship(
        'ClassroomModel',
        back_populates='students'
    )
    