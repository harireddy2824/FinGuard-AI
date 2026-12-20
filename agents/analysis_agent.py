def analyze_finances(data):
    """Calculates financial metrics and stock trends"""
    income = data['income']
    emi = data['emi']
    expenses = data['expenses']
    stock_prices = data['stock_prices']

    emi_ratio = emi / income if income > 0 else 0
    savings = income - emi - expenses

    stock_trend = 'N/A'
    if len(stock_prices) >= 2:
        if stock_prices[-1] > stock_prices[0]:
            stock_trend = 'increasing'
        elif stock_prices[-1] < stock_prices[0]:
            stock_trend = 'decreasing'
        else:
            stock_trend = 'stable'

    return {
        'emi_ratio': emi_ratio,
        'savings': savings,
        'stock_trend': stock_trend
    }
