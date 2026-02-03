import pytest
from db import SessionLocal
from models import Student


@pytest.fixture
def db():
    session = SessionLocal()
    yield session
    session.close()


def test_add_student(db):
    student = Student(name="Oleg")
    db.add(student)
    db.commit()
    db.refresh(student)

    assert student.id is not None

    # очистка
    db.delete(student)
    db.commit()


def test_update_student(db):
    student = Student(name="Old Name")
    db.add(student)
    db.commit()
    db.refresh(student)

    student.name = "New Name"
    db.commit()

    updated = db.get(Student, student.id)
    assert updated.name == "New Name"

    # очистка
    db.delete(student)
    db.commit()


def test_soft_delete_student(db):
    student = Student(name="To delete")
    db.add(student)
    db.commit()
    db.refresh(student)

    student.is_deleted = True
    db.commit()

    deleted = db.get(Student, student.id)
    assert deleted.is_deleted is True

    # финальная очистка
    db.delete(student)
    db.commit()
