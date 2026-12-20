def assess_risk(analysis):
    """Determines risk level based on EMI ratio and savings"""
    emi_ratio = analysis['emi_ratio']
    savings = analysis['savings']

    if emi_ratio > 0.25:
        risk_level = 'High Risk'
    elif 0.15 <= emi_ratio <= 0.25:
        risk_level = 'Medium Risk'
    else:
        risk_level = 'Low Risk'

    flags = []
    if savings <= 0:
        flags.append('No savings or negative balance')

    return {
        'risk_level': risk_level,
        'flags': flags
    }
