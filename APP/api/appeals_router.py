from fastapi import APIRouter, HTTPException
from ..schemas.appeal_model import AppealIn, AppealOut
from ..application.appeal_service import AppealService

router = APIRouter(prefix="/appeals", tags=["appeals"])
_service = AppealService(data_dir="data")

@router.post("", response_model=AppealOut)
def create_appeal(appeal: AppealIn):
    try:
        saved = _service.create(appeal)
        return {"status": "ok", "file": str(saved)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка сохранения: {e}")
