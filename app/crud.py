
from sqlalchemy.orm import Session
from app import models, schemas


def create_record(db: Session, record: schemas.RecordCreate):
    db_record = models.Record(
        title=record.title,
        content=record.content,
        category=record.category
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


def get_records(db: Session):
    return db.query(models.Record).all()


def get_record(db: Session, record_id: int):
    return db.query(models.Record).filter(
        models.Record.id == record_id
    ).first()


def update_record(db: Session, record_id: int, data: schemas.RecordUpdate):
    db_record = get_record(db, record_id)

    if db_record:
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(db_record, key, value)

        db.commit()
        db.refresh(db_record)

    return db_record


def delete_record(db: Session, record_id: int):
    db_record = get_record(db, record_id)

    if db_record:
        db.delete(db_record)
        db.commit()

    return db_record
