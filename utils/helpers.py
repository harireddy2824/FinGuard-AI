def format_currency(amount):
    """Formats a number as Indian Rupee string"""
    return f"₹{amount:,.2f}"

def format_percent(ratio):
    """Formats a decimal ratio as percentage string"""
    return f"{ratio:.1%}"

def get_risk_color(risk_level):
    """Returns a color string for Streamlit UI based on risk level"""
    return {
        'High Risk': '🔴',
        'Medium Risk': '🟡',
        'Low Risk': '🟢'
    }.get(risk_level, '⚪')

def parse_stock_prices(raw_input):
    """Parses a comma-separated string of stock prices into a list of floats"""
    try:
        return [float(p.strip()) for p in raw_input.split(',') if p.strip()]
    except ValueError:
        return []
