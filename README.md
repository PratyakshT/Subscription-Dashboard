# 💳 Subscription Tracker & Renewal Dashboard

A personal finance web application designed to aggregate recurring SaaS applications and streaming subscriptions, track upcoming renewal deadlines, and monitor monthly cash-flow burn in real time.

---

## 🌟 Key Features

- **Cost Uniformity Engine (Server-Side)**: Automatically parses and normalizes both monthly and annual subscription rates down to a standard monthly burn figure.
- **Date Intersect Calculator (Server-Side)**: Evaluates upcoming renewal calendar dates against current dates to compute remaining days and flag urgent renewals (≤ 7 days) with an amber **"Renewing Soon"** badge.
- **The "Vibe Check" (Savings Simulation)**: Interactive **Active / Paused** toggle switches allow users to pause subscriptions without deleting them. Pausing instantly greys out the row visually and updates backend metrics to simulate real-time monthly savings.
- **Strict Architecture Separation**: Zero business logic on the frontend. Computations, urgency checks, and cost calculations are handled strictly on the backend.
- **Modern Glassmorphism UI**: Built with responsive Vanilla CSS featuring dark gradients, glassmorphism panels, and smooth micro-animations.

---

## 🛠️ Tech Stack

- **Backend**: Python 3, [FastAPI](https://fastapi.tiangolo.com/), [Pydantic](https://docs.pydantic.dev/)
- **Server**: [Uvicorn](https://www.uvicorn.org/) (ASGI)
- **Frontend**: Vanilla HTML5, Vanilla CSS3 (Glassmorphism & Custom Design System), Vanilla ES6 JavaScript (Fetch API)
- **Data Store**: In-Memory State Management (Lightweight MVP)

---

## 📂 Project Structure

```text
FinDashboard/
├── main.py              # FastAPI server, endpoints, and server-side business logic
├── requirements.txt     # Python dependencies (FastAPI, Uvicorn, Pydantic)
├── static/
│   ├── index.html       # Semantic HTML layout (Entry form, Metrics cards, Grid table)
│   ├── styles.css       # Custom styling, dark mode theme & animations
│   └── app.js           # Client-side API integration & DOM updates
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/PratyakshT/FinDashboard.git
cd FinDashboard
```

### 2. Set Up Virtual Environment

**On Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\activate
```

**On macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
uvicorn main:app --reload --port 8000
```

Open your browser and navigate to:
👉 **[http://localhost:8000](http://localhost:8000)**

---

## 🔌 API Reference

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Serves the frontend single-page dashboard |
| `GET` | `/api/dashboard` | Returns calculated metrics (`total_monthly_burn`, `upcoming_renewals_count`) and enriched subscription list |
| `POST` | `/api/subscriptions` | Adds a new subscription (`service_name`, `cost`, `billing_cycle`, `next_renewal_date`) |
| `PATCH` | `/api/subscriptions/{id}/toggle` | Toggles active/paused state for a subscription and recalculates burn rate |

---

## 📸 Screenshots & Workflow

1. **Add Subscription**: Input service name, cost, choose Monthly/Yearly cycle, and select a renewal date.
2. **Review Metrics**: Watch the *Total Monthly Burn* and *Upcoming Renewals* cards update instantly.
3. **Simulate Savings**: Toggle the switch to "Paused" — the row greys out and the monthly burn reduces immediately.
