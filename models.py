
from dataclasses import dataclass
from decimal import Decimal
from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class LoanInput(BaseModel):
    loan_id: str = Field(min_length=1)
    customer_name: str = Field(min_length=1)
    loan_amount_inr: Decimal = Field(gt=0)
    status: Literal["Approved", "Pending", "Rejected"]
    issue_date: date

    @field_validator("customer_name")
    @classmethod
    def validate_customer_name(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Customer name cannot be blank")
        return value.strip()


@dataclass
class LoanRecord:
    loan_id: str
    customer_name: str
    loan_amount_inr: Decimal
    status: str
    issue_date: date


@dataclass
class LoanSummary:
    total_records: int
    total_amount: Decimal
    approved_count: int
    approved_amount: Decimal
    pending_count: int
    pending_amount: Decimal
    rejected_count: int
    rejected_amount: Decimal
