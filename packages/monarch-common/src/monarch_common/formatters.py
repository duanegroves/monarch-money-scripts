"""Formatting utilities for financial data."""


def parse_dollar_amount(text: str) -> float:
    """
    Converts a currency string to float.
    
    Examples:
        '$65,804.05' -> 65804.05
        '$1,234.56' -> 1234.56
        '($100.00)' -> -100.00 (negative for parentheses)
    
    Args:
        text: Currency string with dollar sign and optional commas
        
    Returns:
        Float value of the amount
    """
    # Remove dollar sign, commas, and whitespace
    cleaned = text.replace("$", "").replace(",", "").strip()
    
    # Handle negative amounts in parentheses: ($100.00)
    if cleaned.startswith("(") and cleaned.endswith(")"):
        cleaned = "-" + cleaned[1:-1]
    
    return float(cleaned)