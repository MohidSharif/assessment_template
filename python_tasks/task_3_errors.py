# Task: Error Handling & Resilience
# Goal: Calculate a discount safely.

def calculate_discount(price, discount_percent):
    """
    Instructions: Handle cases where discount_percent is 0 
    or if inputs are strings/None. Return 0 for invalid inputs.
    """
    valid = "0123456789."

    if isinstance(discount_percent, str):
        if discount_percent == "0":
            return 0
        
        for c in discount_percent:
            if c not in valid:
                return 0
    
    return price * float(discount_percent)/100
    

# Test Case
print(calculate_discount(100, "10")) # Should return 0 or handle conversion
print(calculate_discount(100, 0))    # Should return 0
print(calculate_discount(100, 90))    # Should return 0
print(calculate_discount(100, "10,0"))    # Should return 0