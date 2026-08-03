"""
clean_price.py

A simple Python function to convert messy price text into a float.
"""

def clean_price(text: str) -> float:
    """
    Convert messy price text into a float.

    Args:
        text: A string containing a price, such as "Rs. 499" or "$12.50".

    Returns:
        The cleaned price as a float.
        Returns 0.0 if the string contains no digits.
    """

    # Guard clause: Stop early if there are no digits.
    if not any(char.isdigit() for char in text):
        return 0.0

    # Keep only digits and decimal point.
    cleaned_text = ""

    for char in text:
        if char.isdigit() or char == ".":
            cleaned_text += char

    # Remove unwanted dots from the beginning or end.
    cleaned_text = cleaned_text.strip(".")

    return float(cleaned_text)


sample_prices = [
    "Rs. 499",
    "$12.50",
    "FREE",
    "1,299.00",
    ""
]

print("Original Price -> Cleaned Price")

for price in sample_prices:
    print(f"{price!r:>10} -> {clean_price(price)}")