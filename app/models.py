from pydantic import BaseModel
from typing import Optional, List
from enum import Enum


# Enum for employment status
class EmploymentStatus(str, Enum):
    EMPLOYED = "employed"
    SELF_EMPLOYED = "self_employed"
    UNEMPLOYED = "unemployed"
    RETIRED = "retired"
    STUDENT = "student"


# Enum for risk levels
class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class CustomerInput(BaseModel):
    customer_id: str
    age: int
    annual_income: float
    credit_score: int
    employment_status: EmploymentStatus
    debt_to_income_ratio: float
    missed_payments_last_12m: int
    account_age_months: int
    active_loans_count: int
    requested_amount: float
    country_risk_score: int = 1  # 1 = low risk, 5 = high risk


class RiskFactor(BaseModel):
    name: str
    score: float
    weight: float
    contribution: float
    description: str


class RiskScoreResult(BaseModel):
    customer_id: str
    total_score: float
    risk_level: RiskLevel
    factors: List[RiskFactor]
    recommendation: str
    max_approved_amount: Optional[float] = None
