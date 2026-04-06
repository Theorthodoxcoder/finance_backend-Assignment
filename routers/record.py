from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas
from dependencies import get_db, require_role

router = APIRouter()

# CREATE RECORD
@router.post("/records")
def create_record(
    record: schemas.RecordCreate,
    db: Session = Depends(get_db),
    user = Depends(require_role(["admin"]))
):
    new_record = models.Record(**record.dict())
    db.add(new_record)
    db.commit()
    db.refresh(new_record)
    return new_record


# GET ALL RECORDS
@router.get("/records")
def get_records(
    type: str = None,
    category: str = None,
    db: Session = Depends(get_db),
    date: str = None,
    user = Depends(require_role(["admin", "analyst", "viewer"]))
):
    query = db.query(models.Record)

    if type:
        query = query.filter(models.Record.type == type)

    if category:
        query = query.filter(models.Record.category == category)

    if date:
        query = query.filter(models.Record.date == date)

    return query.all()

@router.put("/records/{id}")
def update_record(
    id: int,
    record: schemas.RecordCreate,
    db: Session = Depends(get_db),
    user = Depends(require_role(["admin"]))
):
    db_record = db.query(models.Record).filter(models.Record.id == id).first()

    if not db_record:
        raise HTTPException(status_code=404, detail="Record not found")

    for key, value in record.dict().items():
        setattr(db_record, key, value)

    db.commit()
    return db_record

@router.delete("/records/{id}")
def delete_record(
    id: int,
    db: Session = Depends(get_db),
    user = Depends(require_role(["admin"]))
):
    record = db.query(models.Record).filter(models.Record.id == id).first()

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    db.delete(record)
    db.commit()
    return {"message": "Deleted successfully"}