from fastapi import APIRouter
from schemas import UserCreate

router = APIRouter()

users_db = []

@router.post("/")
def create_user(user: UserCreate):
    users_db.append(user)
    return {"message": "User created", "user": user}

@router.get("/")
def get_users():
    return users_db
