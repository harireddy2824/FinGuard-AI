def generate_insights(data, analysis, risk):
    """Generates human-readable financial insights"""
    insights = []

    emi_ratio = analysis['emi_ratio']
    savings = analysis['savings']
    risk_level = risk['risk_level']

    if risk_level == 'High Risk':
        insights.append(f"Your EMI is high compared to your income ({emi_ratio:.1%}). Consider reducing debt or increasing income.")
    elif risk_level == 'Medium Risk':
        insights.append(f"Your EMI to income ratio is {emi_ratio:.1%}, which is moderate. Monitor your expenses closely.")
    else:
        insights.append(f"Your EMI to income ratio is healthy at {emi_ratio:.1%}.")

    if savings > 0:
        insights.append(f"You have ₹{savings:,.2f} in monthly savings. Consider investing for future goals.")
    else:
        insights.append(f"Warning: You have no savings (₹{savings:,.2f}). Reduce expenses or increase income urgently.")

    if analysis['stock_trend'] != 'N/A':
        insights.append(f"Your stock portfolio is {analysis['stock_trend']}.")

    return insights
