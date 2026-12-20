def process_input(income, emi, expenses, stock_prices=None):
    """Takes user input and returns structured data"""
    return {
        'income': float(income),
        'emi': float(emi),
        'expenses': float(expenses),
        'stock_prices': [float(p) for p in stock_prices] if stock_prices else []
    }
