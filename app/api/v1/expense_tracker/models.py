from datetime import date
from decimal import Decimal

from sqlalchemy import Date, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base

# <python_attr>: Mapped[<python_type>] = mapped_column(<SQL_type>, <options>)
class Expense(Base):
    __tablename__ = "expenses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    vendor: Mapped[str] = mapped_column(String(255))
    amount: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    date: Mapped[date] = mapped_column(Date)
    category: Mapped[str] = mapped_column(String(50))




# class Expense(Base):
#     __tablename__ = "expenses"

#     id = Column(Integer, primary_key=True, autoincrement=True)
#     vendor = Column(String(255), nullable=False)
#     amount = Column(Numeric(12, 2), nullable=False)
#     date = Column(Date, nullable=False)
#     category = Column(String(50), nullable=False)
