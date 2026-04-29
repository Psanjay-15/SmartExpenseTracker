from fastapi import APIRouter

from app.api.v1.expense_tracker.routes import router as expense_tracker_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(expense_tracker_router)
