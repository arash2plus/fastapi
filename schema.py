from pydantic import BaseModel, Field, field_validator
from decimal import Decimal, ROUND_HALF_UP
import re


class CostModel(BaseModel):
    id: int = Field(gt=0)
    description: str = Field(min_length=5, max_length=200)
    amount: float = Field(..., gt=0)

    @field_validator("description")
    def validate_name(cls, value):
        pattern = r"^[a-zA-Z\s]+$"
        if not bool(re.match(pattern, value)):
            raise ValueError(
                "description cannot contain numbers,special characters or symbols"
            )
        return value

    @field_validator("amount")
    def amount_must_have_two_decimals(cls, value):
        decimal_value = Decimal(str(value)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        if decimal_value != Decimal(str(value)):
            raise ValueError("Amount must have exactly 2 decimal places")
        return float(decimal_value)
