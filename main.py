from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import datetime
import uuid

app = FastAPI(title="Subscription Tracker API")

# --- Models ---
class SubscriptionCreate(BaseModel):
    service_name: str
    cost: float
    billing_cycle: str  # "Monthly" or "Yearly"
    next_renewal_date: str  # YYYY-MM-DD

class Subscription(SubscriptionCreate):
    id: str
    is_paused: bool = False
    monthly_cost: float
    days_until_renewal: int
    is_urgent: bool

# --- State Management (In-Memory MVP) ---
subscriptions_db = []

# --- Business Logic (Cost Uniformity Engine & Date Intersect Calculator) ---

def calculate_monthly_cost(cost: float, cycle: str) -> float:
    """Cost Uniformity Engine: Normalizes cost to a monthly rate."""
    if cycle.lower() == 'yearly':
        return round(cost / 12, 2)
    return round(cost, 2)

def calculate_renewal_metrics(date_str: str):
    """Date Intersect Calculator: Computes days remaining and urgency."""
    today = datetime.date.today()
    renewal_date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
    
    diff_days = (renewal_date - today).days
    
    # Urgent if renewing within 7 days (and not already past, though for MVP we just check 0 to 7)
    is_urgent = 0 <= diff_days <= 7
    return diff_days, is_urgent

def enrich_subscription(sub: dict) -> dict:
    """Dynamically applies backend logic to a stored subscription."""
    diff_days, is_urgent = calculate_renewal_metrics(sub["next_renewal_date"])
    monthly_cost = calculate_monthly_cost(sub["cost"], sub["billing_cycle"])
    
    # Return enriched dict
    return {
        **sub,
        "monthly_cost": monthly_cost,
        "days_until_renewal": diff_days,
        "is_urgent": is_urgent
    }

# --- Endpoints ---

@app.get("/api/dashboard")
def get_dashboard_data():
    enriched_subs = [enrich_subscription(s) for s in subscriptions_db]
    
    # Calculate top metrics (excluding paused items from the burn rate)
    active_monthly_burn = sum(s["monthly_cost"] for s in enriched_subs if not s["is_paused"])
    
    # Upcoming renewals alert count (excluding paused items as well)
    upcoming_renewals_count = sum(1 for s in enriched_subs if s["is_urgent"] and not s["is_paused"])
    
    # Sort subscriptions by days_until_renewal so urgent ones are at the top
    enriched_subs.sort(key=lambda x: x["days_until_renewal"])

    return {
        "metrics": {
            "total_monthly_burn": round(active_monthly_burn, 2),
            "upcoming_renewals_count": upcoming_renewals_count
        },
        "subscriptions": enriched_subs
    }

@app.post("/api/subscriptions")
def add_subscription(sub: SubscriptionCreate):
    new_sub = sub.model_dump()
    new_sub["id"] = str(uuid.uuid4())
    new_sub["is_paused"] = False
    
    subscriptions_db.append(new_sub)
    return {"status": "success", "id": new_sub["id"]}

@app.patch("/api/subscriptions/{sub_id}/toggle")
def toggle_subscription(sub_id: str):
    for sub in subscriptions_db:
        if sub["id"] == sub_id:
            sub["is_paused"] = not sub["is_paused"]
            return {"status": "success", "is_paused": sub["is_paused"]}
    raise HTTPException(status_code=404, detail="Subscription not found")

# --- Static File Serving (Frontend) ---
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def read_root():
    return FileResponse("static/index.html")

