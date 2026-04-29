from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from .models import CustomerInput, RiskScoreResult
from .scorer import calculate_risk


STATIC_DIR = Path(__file__).parent / "static"

# create the fastapi app
app = FastAPI(
    title="Customer Risk Scoring API",
    description="Score customer credit/loan risk based on weighted financial and behavioral factors.",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def index():
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/score", response_model=RiskScoreResult)
def score_customer(customer: CustomerInput) -> RiskScoreResult:
    # calculate and return the risk score for a customer
    result = calculate_risk(customer)
    return result


@app.post("/score/batch", response_model=list[RiskScoreResult])
def score_batch(customers: list[CustomerInput]) -> list[RiskScoreResult]:
    # check that batch size is not too large
    if len(customers) > 100:
        raise HTTPException(status_code=400, detail="Batch size cannot exceed 100 customers.")

    # score each customer and collect results
    results = []
    for c in customers:
        result = calculate_risk(c)
        results.append(result)
    return results


@app.get("/health")
def health():
    return JSONResponse({"status": "ok"})
