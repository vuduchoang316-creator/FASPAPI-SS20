from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship


class ClassroomModel(Base):
    __tablename__ = 'classrooms'
    id = Column(Integer,primary_key=True,autoincrement=True)
    class_code = Column(String(20),nullable=False,unique=True)
    class_name = Column(String(50),nullable=False)
    max_students = Column(Integer,nullable=False)
    status = Column(String(50),nullable=False)

    students = relationship(
        'StudentModel',
        back_populates='classroom'
    )

    