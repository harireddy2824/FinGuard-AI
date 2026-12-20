import streamlit as st
from main import run_financial_analysis
from utils.helpers import format_currency, format_percent, get_risk_color, parse_stock_prices

st.set_page_config(page_title="FinGuard AI", page_icon="💰", layout="centered")

st.title("💰 FinGuard AI")
st.caption("Your personal multi-agent financial analysis system")
st.divider()

# --- Input Section ---
st.subheader("📋 Enter Your Financial Details")

col1, col2 = st.columns(2)
with col1:
    income = st.number_input("Monthly Income (₹)", min_value=0.0, step=1000.0, value=50000.0)
    emi = st.number_input("Total Monthly EMI (₹)", min_value=0.0, step=500.0, value=15000.0)
with col2:
    expenses = st.number_input("Monthly Expenses (₹)", min_value=0.0, step=500.0, value=20000.0)
    stock_input = st.text_input("Stock Prices (comma-separated, optional)", placeholder="e.g. 100, 105, 110")

st.divider()

if st.button("🔍 Analyze My Finances", use_container_width=True):
    if income <= 0:
        st.error("Please enter a valid income greater than 0.")
    else:
        stock_prices = parse_stock_prices(stock_input) if stock_input else []
        report = run_financial_analysis(income, emi, expenses, stock_prices)

        summary = report['financial_summary']
        risk = report['risk_assessment']
        risk_icon = get_risk_color(risk['risk_level'])

        # --- Risk Badge ---
        st.subheader("🛡️ Risk Assessment")
        st.markdown(f"### {risk_icon} {risk['risk_level']}")
        if risk['flags']:
            for flag in risk['flags']:
                st.warning(f"⚠️ {flag}")

        st.divider()

        # --- Financial Summary ---
        st.subheader("📊 Financial Summary")
        c1, c2, c3 = st.columns(3)
        c1.metric("Monthly Income", format_currency(summary['income']))
        c2.metric("Total EMI", format_currency(summary['emi']))
        c3.metric("Expenses", format_currency(summary['expenses']))

        c4, c5, c6 = st.columns(3)
        c4.metric("Savings", format_currency(summary['savings']))
        c5.metric("EMI/Income Ratio", summary['emi_ratio'])
        c6.metric("Stock Trend", summary['stock_trend'].capitalize() if summary['stock_trend'] != 'N/A' else 'N/A')

        st.divider()

        # --- Insights ---
        st.subheader("💡 Insights")
        for insight in report['insights']:
            st.info(insight)

        st.divider()

        # --- Suggestions ---
        st.subheader("✅ Suggestions")
        for suggestion in report['suggestions']:
            st.success(f"• {suggestion}")
