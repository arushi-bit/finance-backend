from fastapi import APIRouter
from schemas import RecordCreate

router = APIRouter()

records_db = []

@router.post("/")
def create_record(record: RecordCreate):
    records_db.append(record)
    return {"message": "Record added", "record": record}

@router.get("/")
def get_records():
    return records_db
