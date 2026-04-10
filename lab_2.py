from sqlalchemy import ForeignKey, create_engine, Column, Integer, String, DateTime,Date, select, text
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column,relationship
from sqlalchemy.orm import sessionmaker
database_url = r'mssql+pyodbc://sas:1234@15-2-441-13\MYMSSQLSERVER/uutw66_laba_sql?driver=ODBC+driver+17+for+SQL+Server'
engine = create_engine(database_url,echo=True)
# ЗАДАНИЕ 1,2

class Base(DeclarativeBase):
    pass

class GROUPS(Base):
    __tablename__ = 'GROUPS'
    GROUP_ID : Mapped[int] = mapped_column(primary_key=True)
    NAME_GROUP: Mapped[str] = mapped_column(String(15),nullable=False)
    COURSE:Mapped[int]

class STUDENTS(Base):
    __tablename__ = 'STUDENTS'
    STUDENT_ID: Mapped[int] = mapped_column(primary_key=True)
    NAME_STUDENT: Mapped[str] = mapped_column(String(35),nullable=False)
    SURNAME_STUDENT: Mapped[str] = mapped_column(String(35),nullable=False)
    STUDENTS_SECONDNAME: Mapped[str] = mapped_column(String(35),nullable=False)
    BIRTHDAY: Mapped[DateTime] = mapped_column(Date)
    GROUP_ID: Mapped[int] = mapped_column(ForeignKey("GROUPS.GROUP_ID"))

class SUBJECTS(Base):
    __tablename__ = 'SUBJECTS'
    SUBJECT_ID: Mapped[int] = mapped_column(primary_key=True)
    SUBJECT_NAME: Mapped[str] = mapped_column(String(50),nullable=False)
    SUBJECT_HOURS: Mapped[int]

class PLANN(Base):
    __tablename__ = 'PLANN'
    SUBJECT_ID: Mapped[int] = mapped_column(ForeignKey("SUBJECTS.SUBJECT_ID"),primary_key=True)
    GROUP_ID: Mapped[int] = mapped_column(ForeignKey("GROUPS.GROUP_ID"),primary_key=True)

Base.metadata.create_all(engine)
# ЗАДАНИЕ 3
Session = sessionmaker(bind=engine)
session = Session()

def insert_groups():
    group1 = GROUPS(NAME_GROUP = 'ПО135', COURSE = '1')
    group2 = GROUPS(NAME_GROUP = 'ПО235', COURSE = '2')
    group3 = GROUPS(NAME_GROUP = 'ПО335', COURSE = '3')
    session.add(group1)
    session.add(group2)
    session.add(group3)
    session.commit()

def insert_subjects():
    subject1 = SUBJECTS(SUBJECT_NAME ='Физика',SUBJECT_HOURS ='200')
    subject2 = SUBJECTS(SUBJECT_NAME ='Математика',SUBJECT_HOURS ='120')
    subject3 = SUBJECTS(SUBJECT_NAME ='Основы алгоритмизации',SUBJECT_HOURS ='70')
    subject4 = SUBJECTS(SUBJECT_NAME ='Проектирование БД',SUBJECT_HOURS ='130')
    subject5 = SUBJECTS(SUBJECT_NAME ='Средства визуального программирования',SUBJECT_HOURS ='90')
    subject6 = SUBJECTS(SUBJECT_NAME ='Объектно-ориентированное программирование',SUBJECT_HOURS ='70')
    session.add(subject1)
    session.add(subject2)
    session.add(subject3)
    session.add(subject4)
    session.add(subject5)
    session.add(subject6)
    session.commit()

def insert_students():
    student1 = STUDENTS(NAME_STUDENT ='Федоренко',SURNAME_STUDENT ='П.',STUDENTS_SECONDNAME ='Р.',BIRTHDAY = '1997-12-25',GROUP_ID=1)
    student2 = STUDENTS(NAME_STUDENT ='Зингел',SURNAME_STUDENT ='О.',STUDENTS_SECONDNAME ='NULL',BIRTHDAY = '1985-12-25',GROUP_ID=1)
    student3 = STUDENTS(NAME_STUDENT ='Савицкаян',SURNAME_STUDENT ='Н.',STUDENTS_SECONDNAME ='NULL',BIRTHDAY = '1987-09-22',GROUP_ID=2)
    student4 = STUDENTS(NAME_STUDENT ='Ковальчук',SURNAME_STUDENT ='М.',STUDENTS_SECONDNAME ='E.',BIRTHDAY = '1992-06-17',GROUP_ID=2)
    student5 = STUDENTS(NAME_STUDENT ='Ковриго',SURNAME_STUDENT ='Т.',STUDENTS_SECONDNAME ='Р.',BIRTHDAY = '1992-05-13',GROUP_ID=3)
    student6 = STUDENTS(NAME_STUDENT ='Шарапо',SURNAME_STUDENT ='Н.',STUDENTS_SECONDNAME ='NULL',BIRTHDAY = '1992-08-14',GROUP_ID=3)
    session.add(student1)
    session.add(student2)
    session.add(student3)
    session.add(student4)
    session.add(student5)
    session.add(student6)
    session.commit()

def insert_plann():
    plan1 = PLANN(GROUP_ID =1,SUBJECT_ID =1)
    plan2 = PLANN(GROUP_ID =1,SUBJECT_ID =2)
    plan3 = PLANN(GROUP_ID =2,SUBJECT_ID =3)
    plan4 = PLANN(GROUP_ID =2,SUBJECT_ID =4)
    plan5 = PLANN(GROUP_ID =3,SUBJECT_ID =5)
    plan6 = PLANN(GROUP_ID =3,SUBJECT_ID =6)
    session.add(plan1)
    session.add(plan2)
    session.add(plan3)
    session.add(plan4)
    session.add(plan5)
    session.add(plan6)
    session.commit()

insert_groups()
insert_subjects()
insert_students()
insert_plann()
# ЗАДАНИЕ 4
new_g = GROUPS(NAME_GROUP="ПО134", COURSE=1)
session.add(new_g)
session.commit()
session.query(PLANN).filter(PLANN.GROUP_ID == 1).update({PLANN.GROUP_ID: new_g.GROUP_ID})
session.query(STUDENTS).filter(STUDENTS.GROUP_ID == 1).update({STUDENTS.GROUP_ID: new_g.GROUP_ID})
session.commit()
# ЗАДАНИЕ 5
old_g = session.query(GROUPS).filter(GROUPS.NAME_GROUP == "ПО135").first()
if old_g:
    session.delete(old_g)
    session.commit()
# ЗАДАНИЕ 6
session.query(SUBJECTS).filter(SUBJECTS.SUBJECT_NAME == "Средства визуального программирования").update({SUBJECTS.SUBJECT_HOURS: 120})
session.query(SUBJECTS).filter(SUBJECTS.SUBJECT_NAME == "Объектно-ориентированное программирование").update({SUBJECTS.SUBJECT_HOURS: 100})
session.commit()
# ЗАДАНИЕ 7
session.execute(text("ALTER TABLE SUBJECTS ADD CERTIFICATION NVARCHAR(15)"))
session.commit()
SUBJECTS.__table__.append_column(Column('CERTIFICATION', String(15)))
session.query(SUBJECTS).filter(SUBJECTS.SUBJECT_ID.in_([1, 2, 4, 5, 6])).update({"CERTIFICATION": "Экзамен"})
session.query(SUBJECTS).filter(SUBJECTS.SUBJECT_ID == 3).update({"CERTIFICATION": "Зачет"})
session.commit()
# ЗАДАНИЕ 8
session.execute(text("ALTER TABLE STUDENTS DROP COLUMN STUDENTS_SECONDNAME"))
session.commit()

