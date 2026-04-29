from .models import CustomerInput, RiskFactor, RiskLevel, RiskScoreResult


# weights for each factor
CREDIT_SCORE_WEIGHT = 0.25
DEBT_TO_INCOME_WEIGHT = 0.20
PAYMENT_HISTORY_WEIGHT = 0.20
INCOME_ADEQUACY_WEIGHT = 0.15
EMPLOYMENT_WEIGHT = 0.10
LOAN_BURDEN_WEIGHT = 0.05
ACCOUNT_AGE_WEIGHT = 0.03
COUNTRY_RISK_WEIGHT = 0.02


def calculate_risk(customer: CustomerInput) -> RiskScoreResult:
    factors = []
    total_score = 0.0

    # score credit score
    credit_score = customer.credit_score
    if credit_score >= 750:
        credit_raw = 10
        credit_desc = "Excellent credit score"
    elif credit_score >= 700:
        credit_raw = 25
        credit_desc = "Good credit score"
    elif credit_score >= 650:
        credit_raw = 50
        credit_desc = "Fair credit score"
    elif credit_score >= 600:
        credit_raw = 70
        credit_desc = "Poor credit score"
    else:
        credit_raw = 90
        credit_desc = "Very poor credit score"

    credit_contribution = credit_raw * CREDIT_SCORE_WEIGHT
    total_score += credit_contribution
    factors.append(RiskFactor(
        name="Credit Score",
        score=round(credit_raw, 2),
        weight=CREDIT_SCORE_WEIGHT,
        contribution=round(credit_contribution, 2),
        description=credit_desc,
    ))

    # score debt to income ratio
    dti = customer.debt_to_income_ratio
    if dti < 0.20:
        dti_raw = 10
        dti_desc = "Low debt-to-income ratio"
    elif dti < 0.35:
        dti_raw = 30
        dti_desc = "Moderate debt-to-income ratio"
    elif dti < 0.50:
        dti_raw = 60
        dti_desc = "High debt-to-income ratio"
    else:
        dti_raw = 90
        dti_desc = "Very high debt-to-income ratio"

    dti_contribution = dti_raw * DEBT_TO_INCOME_WEIGHT
    total_score += dti_contribution
    factors.append(RiskFactor(
        name="Debt-to-Income Ratio",
        score=round(dti_raw, 2),
        weight=DEBT_TO_INCOME_WEIGHT,
        contribution=round(dti_contribution, 2),
        description=dti_desc,
    ))

    # score payment history
    missed = customer.missed_payments_last_12m
    if missed == 0:
        payment_raw = 5
        payment_desc = "No missed payments in last 12 months"
    elif missed == 1:
        payment_raw = 35
        payment_desc = "1 missed payment in last 12 months"
    elif missed <= 3:
        payment_raw = 65
        payment_desc = f"{missed} missed payments in last 12 months"
    else:
        payment_raw = 95
        payment_desc = f"{missed} missed payments — high delinquency risk"

    payment_contribution = payment_raw * PAYMENT_HISTORY_WEIGHT
    total_score += payment_contribution
    factors.append(RiskFactor(
        name="Payment History",
        score=round(payment_raw, 2),
        weight=PAYMENT_HISTORY_WEIGHT,
        contribution=round(payment_contribution, 2),
        description=payment_desc,
    ))

    # score income adequacy
    if customer.annual_income == 0:
        ratio = 999
    else:
        ratio = customer.requested_amount / customer.annual_income

    if ratio < 0.5:
        income_raw = 10
        income_desc = "Requested amount well within income range"
    elif ratio < 1.0:
        income_raw = 30
        income_desc = "Requested amount moderate relative to income"
    elif ratio < 2.0:
        income_raw = 60
        income_desc = "Requested amount high relative to income"
    else:
        income_raw = 90
        income_desc = "Requested amount very high relative to income"

    income_contribution = income_raw * INCOME_ADEQUACY_WEIGHT
    total_score += income_contribution
    factors.append(RiskFactor(
        name="Income Adequacy",
        score=round(income_raw, 2),
        weight=INCOME_ADEQUACY_WEIGHT,
        contribution=round(income_contribution, 2),
        description=income_desc,
    ))

    # score employment status
    status = customer.employment_status
    if status == "employed":
        employment_raw = 10
        employment_desc = "Stable employment"
    elif status == "self_employed":
        employment_raw = 30
        employment_desc = "Self-employed — moderate income variability"
    elif status == "retired":
        employment_raw = 20
        employment_desc = "Retired — fixed income"
    elif status == "student":
        employment_raw = 65
        employment_desc = "Student — limited income stability"
    elif status == "unemployed":
        employment_raw = 90
        employment_desc = "Unemployed — high income risk"
    else:
        employment_raw = 50
        employment_desc = "Unknown employment status"

    employment_contribution = employment_raw * EMPLOYMENT_WEIGHT
    total_score += employment_contribution
    factors.append(RiskFactor(
        name="Employment Status",
        score=round(employment_raw, 2),
        weight=EMPLOYMENT_WEIGHT,
        contribution=round(employment_contribution, 2),
        description=employment_desc,
    ))

    # score loan burden
    loans = customer.active_loans_count
    if loans == 0:
        loan_raw = 5
        loan_desc = "No existing active loans"
    elif loans <= 2:
        loan_raw = 25
        loan_desc = f"{loans} active loans"
    elif loans <= 4:
        loan_raw = 55
        loan_desc = f"{loans} active loans — elevated burden"
    else:
        loan_raw = 85
        loan_desc = f"{loans} active loans — high loan burden"

    loan_contribution = loan_raw * LOAN_BURDEN_WEIGHT
    total_score += loan_contribution
    factors.append(RiskFactor(
        name="Loan Burden",
        score=round(loan_raw, 2),
        weight=LOAN_BURDEN_WEIGHT,
        contribution=round(loan_contribution, 2),
        description=loan_desc,
    ))

    # score account age
    months = customer.account_age_months
    if months >= 60:
        age_raw = 5
        age_desc = "Long-standing account (5+ years)"
    elif months >= 24:
        age_raw = 20
        age_desc = "Established account (2–5 years)"
    elif months >= 6:
        age_raw = 45
        age_desc = "Relatively new account (6–24 months)"
    else:
        age_raw = 80
        age_desc = "Very new account (<6 months)"

    age_contribution = age_raw * ACCOUNT_AGE_WEIGHT
    total_score += age_contribution
    factors.append(RiskFactor(
        name="Account Age",
        score=round(age_raw, 2),
        weight=ACCOUNT_AGE_WEIGHT,
        contribution=round(age_contribution, 2),
        description=age_desc,
    ))

    # score country risk
    country = customer.country_risk_score
    country_raw = (country - 1) / 4 * 90
    if country == 1:
        country_desc = "Low country risk"
    elif country == 2:
        country_desc = "Below-average country risk"
    elif country == 3:
        country_desc = "Moderate country risk"
    elif country == 4:
        country_desc = "Elevated country risk"
    elif country == 5:
        country_desc = "High country risk"
    else:
        country_desc = "Unknown country risk"

    country_contribution = country_raw * COUNTRY_RISK_WEIGHT
    total_score += country_contribution
    factors.append(RiskFactor(
        name="Country Risk",
        score=round(country_raw, 2),
        weight=COUNTRY_RISK_WEIGHT,
        contribution=round(country_contribution, 2),
        description=country_desc,
    ))

    total_score = round(total_score, 2)

    # determine risk level based on total score
    if total_score < 25:
        risk_level = RiskLevel.LOW
    elif total_score < 50:
        risk_level = RiskLevel.MEDIUM
    elif total_score < 75:
        risk_level = RiskLevel.HIGH
    else:
        risk_level = RiskLevel.CRITICAL

    # build recommendation text
    if risk_level == RiskLevel.LOW:
        recommendation = "Approve — low risk customer. Standard terms apply."
    elif risk_level == RiskLevel.MEDIUM:
        recommendation = "Approve with caution — request additional documentation and apply standard interest rate."
    elif risk_level == RiskLevel.HIGH:
        recommendation = "Conditional approval — require collateral or co-signer. Apply elevated interest rate."
    else:
        recommendation = "Decline — risk score exceeds acceptable threshold."

    # calculate maximum approved amount
    if risk_level == RiskLevel.LOW:
        max_approved_amount = min(customer.requested_amount, customer.annual_income * 2.0)
    elif risk_level == RiskLevel.MEDIUM:
        max_approved_amount = min(customer.requested_amount, customer.annual_income * 1.0)
    elif risk_level == RiskLevel.HIGH:
        max_approved_amount = min(customer.requested_amount, customer.annual_income * 0.5)
    else:
        max_approved_amount = None

    # sort factors by contribution from highest to lowest
    factors = sorted(factors, key=lambda f: f.contribution, reverse=True)

    return RiskScoreResult(
        customer_id=customer.customer_id,
        total_score=total_score,
        risk_level=risk_level,
        factors=factors,
        recommendation=recommendation,
        max_approved_amount=max_approved_amount,
    )
