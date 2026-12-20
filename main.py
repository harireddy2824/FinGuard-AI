from agents.data_agent import process_input
from agents.analysis_agent import analyze_finances
from agents.risk_agent import assess_risk
from agents.insight_agent import generate_insights
from agents.report_agent import generate_report

def run_financial_analysis(income, emi, expenses, stock_prices=None):
    """Main orchestrator that connects all agents"""
    data = process_input(income, emi, expenses, stock_prices)
    analysis = analyze_finances(data)
    risk = assess_risk(analysis)
    insights = generate_insights(data, analysis, risk)
    report = generate_report(data, analysis, risk, insights)
    return report

if __name__ == "__main__":
    report = run_financial_analysis(
        income=50000,
        emi=15000,
        expenses=20000,
        stock_prices=[100, 105, 110]
    )

    print("=== Financial Analysis Report ===\n")
    print(f"Risk Level: {report['risk_assessment']['risk_level']}\n")

    print("Financial Summary:")
    for key, value in report['financial_summary'].items():
        print(f"  {key}: {value}")

    print("\nInsights:")
    for insight in report['insights']:
        print(f"  - {insight}")

    print("\nSuggestions:")
    for suggestion in report['suggestions']:
        print(f"  - {suggestion}")
