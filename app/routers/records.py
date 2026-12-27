
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud, schemas

router = APIRouter(prefix="/records", tags=["Records"])


@router.post("/", response_model=schemas.RecordResponse)
def create_record(record: schemas.RecordCreate, db: Session = Depends(get_db)):
    return crud.create_record(db, record)


@router.get("/", response_model=list[schemas.RecordResponse])
def read_records(db: Session = Depends(get_db)):
    return crud.get_records(db)


@router.get("/{record_id}", response_model=schemas.RecordResponse)
def read_record(record_id: int, db: Session = Depends(get_db)):
    record = crud.get_record(db, record_id)

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    return record


@router.put("/{record_id}", response_model=schemas.RecordResponse)
def update_record(record_id: int, data: schemas.RecordUpdate, db: Session = Depends(get_db)):
    record = crud.update_record(db, record_id, data)

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    return record


@router.delete("/{record_id}")
def remove_record(record_id: int, db: Session = Depends(get_db)):
    record = crud.delete_record(db, record_id)

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    return {"message": "Record deleted successfully"}
