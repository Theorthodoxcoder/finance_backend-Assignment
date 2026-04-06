from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
import models
from dependencies import get_db, require_role

router = APIRouter(prefix="/dashboard")

@router.get("/summary")
def get_summary(
    db: Session = Depends(get_db),
    user = Depends(require_role(["admin", "analyst"]))
):
    
    total_income = db.query(func.sum(models.Record.amount))\
        .filter(models.Record.type == "income").scalar() or 0

    total_expense = db.query(func.sum(models.Record.amount))\
        .filter(models.Record.type == "expense").scalar() or 0

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "net_balance": total_income - total_expense
    }

@router.get("/category")
def category_summary(
    db: Session = Depends(get_db),
    user = Depends(require_role(["admin", "analyst"]))
):
    
    data = db.query(
        models.Record.category,
        func.sum(models.Record.amount)
    ).group_by(models.Record.category).all()

    return [
        {"category": d[0], "total": d[1]}
        for d in data
    ]

@router.get("/recent")
def recent_records(
    db: Session = Depends(get_db),
    user = Depends(require_role(["admin", "analyst"]))
):
    
    return db.query(models.Record)\
        .order_by(models.Record.id.desc())\
        .limit(5)\
        .all()