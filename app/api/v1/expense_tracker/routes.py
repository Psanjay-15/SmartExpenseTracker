from datetime import date as date_type
from decimal import Decimal

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.api.v1.expense_tracker import service
from app.api.v1.expense_tracker.schema import Expense, ExpenseOut
from app.db import get_db

router = APIRouter(prefix="/expense_tracker", tags=["Expense Tracker"])


@router.get("/expenses", response_model=list[ExpenseOut])
async def list_expenses(db: Session = Depends(get_db)):
    return service.getAllExpenses(db)


@router.post("/add_expenses", response_model=ExpenseOut)
async def add_expense(
    file: UploadFile | None = File(None),
    vendor: str | None = Form(None),
    amount: Decimal | None = Form(None),
    date: date_type | None = Form(None),
    category: str | None = Form(None),
    db: Session = Depends(get_db),
):
    if file is not None:
        contents = await file.read()
        return service.addExpense(db, file_bytes=contents, filename=file.filename)

    if vendor is None or amount is None or date is None or category is None:
        raise HTTPException(
            status_code=400,
            detail="Provide either a file or all expense fields (vendor, amount, date, category)",
        )

    expense = Expense(vendor=vendor, amount=amount, date=date, category=category)
    return service.addExpense(db, expense=expense)
