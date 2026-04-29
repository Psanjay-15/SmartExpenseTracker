from datetime import date, datetime
from decimal import Decimal

from dateutil import parser as date_parser
from pydantic import BaseModel, ConfigDict, field_validator


class Expense(BaseModel):
    vendor: str
    amount: Decimal
    date: date
    category: str

    @field_validator("date", mode="before")
    @classmethod
    def _parse_date(cls, v):
        if isinstance(v, date) and not isinstance(v, datetime):
            return v
        if isinstance(v, datetime):
            return v.date()
        if isinstance(v, str) and v.strip():
            return date_parser.parse(v, dayfirst=True).date()
        return v


class ExpenseOut(Expense):
    id: int

    model_config = ConfigDict(from_attributes=True)
