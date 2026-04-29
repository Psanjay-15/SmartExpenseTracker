import json
import os
import tempfile

from sqlalchemy.orm import Session

from app.api.v1.expense_tracker.models import Expense as ExpenseModel
from app.api.v1.expense_tracker.schema import Expense as ExpenseSchema
from app.providers.docparser.docparser import doc_image_parser
from app.providers.llm.ollama import getLLMResponse


def getAllExpenses(db: Session):
    return db.query(ExpenseModel).all()


def addExpense(
    db: Session,
    expense: ExpenseSchema | None = None,
    file_bytes: bytes | None = None,
    filename: str | None = None,
):
    if expense is None:
        if not file_bytes or not filename:
            raise ValueError("Either expense data or a file must be provided")

        suffix = os.path.splitext(filename)[1] or ""
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(file_bytes)
            tmp_path = tmp.name
        try:
            markdown = doc_image_parser(tmp_path)
        finally:
            os.unlink(tmp_path)

        raw = getLLMResponse(markdown)
        parsed = json.loads(raw)
        expense = ExpenseSchema(**parsed)

    db_expense = ExpenseModel(
        vendor=expense.vendor,
        amount=expense.amount,
        date=expense.date,
        category=expense.category,
    )
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense
