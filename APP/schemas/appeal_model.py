from datetime import date
import re
from pydantic import BaseModel, EmailStr, field_validator

CYR = re.compile(r"^[А-ЯЁ][а-яё]+$")
PHONE = re.compile(r"^(?:\+7|8)\d{10}$")

class AppealIn(BaseModel):
    surname: str
    name: str
    birth_date: date
    phone: str
    email: EmailStr

    @field_validator("surname", "name")
    @classmethod
    def v_cyr_capitalized(cls, v: str) -> str:
        if not CYR.fullmatch(v):
            raise ValueError("Должно начинаться с заглавной и содержать только кириллицу")
        return v

    @field_validator("phone")
    @classmethod
    def v_phone(cls, v: str) -> str:
        if not PHONE.fullmatch(v):
            raise ValueError("Формат: +7XXXXXXXXXX или 8XXXXXXXXXX")
        return v


class AppealOut(BaseModel):
    status: str
    file: str