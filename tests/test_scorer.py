import pytest
from app.models import CustomerInput, RiskLevel, EmploymentStatus
from app.scorer import calculate_risk


def test_low_risk_profile():
    # test that a good customer gets low risk
    customer = CustomerInput(
        customer_id="test-001",
        age=35,
        annual_income=100_000,
        credit_score=780,
        employment_status=EmploymentStatus.EMPLOYED,
        debt_to_income_ratio=0.10,
        missed_payments_last_12m=0,
        account_age_months=48,
        active_loans_count=1,
        requested_amount=10_000,
        country_risk_score=1,
    )
    result = calculate_risk(customer)
    assert result.risk_level == RiskLevel.LOW
    assert result.total_score < 25
    assert result.max_approved_amount == 10_000


def test_critical_risk_profile():
    # test that a risky customer gets critical risk
    customer = CustomerInput(
        customer_id="test-002",
        age=35,
        annual_income=80_000,
        credit_score=520,
        employment_status=EmploymentStatus.UNEMPLOYED,
        debt_to_income_ratio=0.70,
        missed_payments_last_12m=6,
        account_age_months=48,
        active_loans_count=6,
        requested_amount=20_000,
        country_risk_score=5,
    )
    result = calculate_risk(customer)
    assert result.risk_level == RiskLevel.CRITICAL
    assert result.total_score >= 75
    assert result.max_approved_amount is None


def test_medium_risk_profile():
    customer = CustomerInput(
        customer_id="test-003",
        age=35,
        annual_income=80_000,
        credit_score=660,
        employment_status=EmploymentStatus.SELF_EMPLOYED,
        debt_to_income_ratio=0.38,
        missed_payments_last_12m=1,
        account_age_months=48,
        active_loans_count=1,
        requested_amount=20_000,
        country_risk_score=1,
    )
    result = calculate_risk(customer)
    assert result.risk_level in (RiskLevel.MEDIUM, RiskLevel.HIGH)


def test_factors_sum_to_total():
    customer = CustomerInput(
        customer_id="test-004",
        age=35,
        annual_income=80_000,
        credit_score=720,
        employment_status=EmploymentStatus.EMPLOYED,
        debt_to_income_ratio=0.25,
        missed_payments_last_12m=0,
        account_age_months=48,
        active_loans_count=1,
        requested_amount=20_000,
        country_risk_score=1,
    )
    result = calculate_risk(customer)
    factor_sum = round(sum(f.contribution for f in result.factors), 2)
    assert abs(factor_sum - result.total_score) < 0.01


def test_score_within_bounds():
    for credit in [350, 500, 650, 720, 800]:
        customer = CustomerInput(
            customer_id="test-005",
            age=35,
            annual_income=80_000,
            credit_score=credit,
            employment_status=EmploymentStatus.EMPLOYED,
            debt_to_income_ratio=0.25,
            missed_payments_last_12m=0,
            account_age_months=48,
            active_loans_count=1,
            requested_amount=20_000,
            country_risk_score=1,
        )
        result = calculate_risk(customer)
        assert 0 <= result.total_score <= 100
