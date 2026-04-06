from fastapi import APIRouter

router = APIRouter()

records_db = []

@router.get("/summary")
def summary():
    income = sum(r.amount for r in records_db if r.type == "income")
    expense = sum(r.amount for r in records_db if r.type == "expense")
    return {
        "total_income": income,
        "total_expense": expense,
        "net_balance": income - expense
    }
