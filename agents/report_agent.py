def generate_report(data, analysis, risk, insights):
    """Combines all outputs into a structured report"""
    return {
        'financial_summary': {
            'income': data['income'],
            'emi': data['emi'],
            'expenses': data['expenses'],
            'savings': analysis['savings'],
            'emi_ratio': f"{analysis['emi_ratio']:.1%}",
            'stock_trend': analysis['stock_trend']
        },
        'risk_assessment': {
            'risk_level': risk['risk_level'],
            'flags': risk['flags']
        },
        'insights': insights,
        'suggestions': _generate_suggestions(risk, analysis)
    }

def _generate_suggestions(risk, analysis):
    """Generate actionable suggestions"""
    suggestions = []

    if risk['risk_level'] == 'High Risk':
        suggestions.append("Prioritize debt repayment")
        suggestions.append("Look for additional income sources")

    if analysis['savings'] <= 0:
        suggestions.append("Create an emergency fund")
        suggestions.append("Cut non-essential expenses")

    if analysis['savings'] > 0:
        suggestions.append("Build 6-month emergency fund")
        suggestions.append("Consider SIP investments")

    return suggestions
