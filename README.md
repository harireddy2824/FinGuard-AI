# 💰 FinGuard AI

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.56%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Architecture](https://img.shields.io/badge/Architecture-Multi--Agent%20Pipeline-2EA44F?style=for-the-badge)

**FinGuard AI** is a modular, multi-agent personal financial analysis application built with Python and Streamlit. It evaluates monthly income, EMI obligations, living expenses, and optional stock price trends through a sequential five-agent pipeline to produce risk classifications, human-readable financial insights, and actionable recommendations.

---

## 📌 Problem Statement & Objectives

### Problem Statement
Individuals often track income, debt EMIs, monthly expenses, and investments in isolation, making it difficult to quickly assess overall financial health, debt burden, and savings capacity.

### Objectives
- Provide an intuitive web interface for entering monthly financial figures (`₹`) and optional stock prices.
- Decompose financial evaluation into focused, single-responsibility agents (data normalization, metric calculation, risk assessment, insight generation, and report assembly).
- Deliver immediate, transparent risk classifications (`Low Risk`, `Medium Risk`, `High Risk`) with actionable recommendations.

---

## ✨ Key Features

- **Interactive Streamlit Dashboard (`app.py`)**: Clean input form for monthly income, total monthly EMI, monthly expenses (in `₹`), and optional comma-separated stock prices, with built-in input validation (`income > 0`).
- **Modular 5-Agent Pipeline (`agents/`)**:
  - **Data Agent**: Converts raw inputs into normalized `float` values and stock price lists.
  - **Analysis Agent**: Computes EMI-to-income ratio, monthly savings (`income - emi - expenses`), and stock price trend (`increasing`, `decreasing`, `stable`, or `N/A`).
  - **Risk Agent**: Classifies risk into `High Risk` (`emi_ratio > 25%`), `Medium Risk` (`15% <= emi_ratio <= 25%`), or `Low Risk` (`emi_ratio < 15%`), and flags zero or negative savings.
  - **Insight Agent**: Generates plain-language explanations of debt load, savings health, and portfolio direction.
  - **Report Agent**: Aggregates the financial summary, risk assessment, insights, and tailored suggestions (e.g., debt repayment, 6-month emergency fund, SIP investments).
- **CLI Execution Support (`main.py`)**: Can be executed directly from the terminal to run a sample analysis without launching the web UI.

---

## 🛠️ Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Language** | Python | Core application and agent pipeline logic |
| **Web UI** | Streamlit | Interactive dashboard, metrics, alerts, and layout |
| **Architecture** | Modular Python Packages | Sequential multi-agent orchestration (`agents/`, `utils/`) |

---

## 🏗️ System Architecture

```mermaid
flowchart LR
    UI["Streamlit UI (app.py)"] -->|"income, emi, expenses, stock_prices"| ORCH["Orchestrator (main.py: run_financial_analysis)"]
    CLI["CLI Runner (main.py __main__)"] --> ORCH

    ORCH --> DA["1. Data Agent (process_input)"]
    DA -->|"Normalized dict"| AA["2. Analysis Agent (analyze_finances)"]
    AA -->|"emi_ratio, savings, stock_trend"| RA["3. Risk Agent (assess_risk)"]
    RA -->|"risk_level, flags"| IA["4. Insight Agent (generate_insights)"]
    DA --> IA
    AA --> IA
    IA -->|"insights list"| RPA["5. Report Agent (generate_report)"]
    DA --> RPA
    AA --> RPA
    RA --> RPA
    RPA -->|"Structured Report Dict"| UI
```

---

## 📁 Project Folder Structure

```text
FinGuardAI/
├── agents/
│   ├── __init__.py          # Exports all five agent functions
│   ├── data_agent.py        # Input normalization (process_input)
│   ├── analysis_agent.py    # Financial metrics & stock trend (analyze_finances)
│   ├── risk_agent.py        # Risk classification & flags (assess_risk)
│   ├── insight_agent.py     # Human-readable insights (generate_insights)
│   └── report_agent.py      # Final report & suggestions (generate_report)
├── utils/
│   ├── __init__.py          # Exports formatting & color helpers
│   └── helpers.py           # Currency, percentage, risk icon, and stock parser helpers
├── app.py                   # Streamlit web application
├── main.py                  # Pipeline orchestrator & CLI sample runner
├── requirements.txt         # Python dependencies (streamlit)
├── .gitignore               # Git exclusion rules
└── README.md                # Project documentation
```

---

## 🔄 Project Workflow

1. **Input Collection**: The user enters Monthly Income, Total Monthly EMI, Monthly Expenses (`₹`), and optional comma-separated stock prices in `app.py` (or passes them to `run_financial_analysis()` in `main.py`).
2. **Input Parsing**: `parse_stock_prices()` in `utils/helpers.py` converts comma-separated stock price text into a list of floats.
3. **Data Normalization**: `process_input()` structures and casts all numeric values to `float`.
4. **Financial Analysis**: `analyze_finances()` calculates `emi_ratio`, `savings`, and `stock_trend` (comparing the first and last price when at least two prices are provided).
5. **Risk Assessment**: `assess_risk()` assigns `High Risk`, `Medium Risk`, or `Low Risk` based on `emi_ratio` thresholds and flags `savings <= 0`.
6. **Insight & Report Generation**: `generate_insights()` and `generate_report()` build the final dictionary containing `financial_summary`, `risk_assessment`, `insights`, and `suggestions`.
7. **Presentation**: `app.py` renders the risk badge, warning flags, 6 summary metric cards, insight callouts, and actionable suggestions.

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.10 or higher
- `pip` package manager

### Steps

1. **Clone the repository**
   ```bash
   git clone <your-repository-url>
   cd FinGuardAI
   ```

2. **Create and activate a virtual environment** (recommended)
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🔐 Environment Variable Configuration

FinGuard AI currently runs **100% locally** using deterministic Python logic and requires **no external API keys, database connections, or environment variables**.

If you extend the project with external LLM or market-data APIs in the future, store secrets in a `.env` file or `.streamlit/secrets.toml` (both are already excluded in `.gitignore`).

---

## ▶️ Running the Application

### Option 1: Launch the Streamlit Web App
```bash
streamlit run app.py
```
Then open the local URL printed in your terminal (typically `http://localhost:8501`).

### Option 2: Run the CLI Orchestrator Sample
```bash
python main.py
```
This runs `run_financial_analysis()` with sample values (`income=50000`, `emi=15000`, `expenses=20000`, `stock_prices=[100, 105, 110]`) and prints the structured report to stdout.

---

## 📚 Module & Python Interface Reference

There are no HTTP/REST API endpoints; the application exposes a Python function interface through `main.py`:

### `run_financial_analysis(income, emi, expenses, stock_prices=None)`
- **Parameters**:
  - `income` (`float | int`): Monthly income.
  - `emi` (`float | int`): Total monthly EMI obligations.
  - `expenses` (`float | int`): Monthly living expenses.
  - `stock_prices` (`list[float] | None`, optional): Historical stock prices for trend evaluation.
- **Returns** (`dict`):
  ```python
  {
      "financial_summary": {
          "income": float,
          "emi": float,
          "expenses": float,
          "savings": float,
          "emi_ratio": str,      # e.g. "30.0%"
          "stock_trend": str     # "increasing" | "decreasing" | "stable" | "N/A"
      },
      "risk_assessment": {
          "risk_level": str,     # "High Risk" | "Medium Risk" | "Low Risk"
          "flags": list[str]
      },
      "insights": list[str],
      "suggestions": list[str]
  }
  ```

---

## ⚠️ Limitations & Future Enhancements

### Current Limitations
- **Rule-Based Logic**: Risk levels, insights, and suggestions use fixed thresholds (`emi_ratio > 0.25`, `0.15 <= emi_ratio <= 0.25`) rather than adaptive ML/LLM reasoning.
- **Simple Stock Trend**: `analyze_finances()` compares only the first and last values in `stock_prices` rather than computing moving averages or volatility.
- **No Persistence**: User inputs and historical reports are not stored in a database across sessions.
- **No Automated Tests**: The repository does not yet include a unit test suite.

### Future Enhancements
- Add interactive charts (e.g., income/EMI/expense breakdown and stock price series visualization) in Streamlit.
- Support CSV/Excel transaction imports and persistent user history.
- Expand stock analytics with percentage return, volatility, and multi-asset portfolio tracking.
- Add `pytest` unit tests for all agents and utility functions.

---

## 👤 Author

**Karri Naga Hari Kiran Reddy**
