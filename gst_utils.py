"""GST calculation utilities for India GST system"""

def calculate_gst(amount, gst_rate):
    """
    Calculate GST amount from a base price
    
    Args:
        amount (float): Base amount (exclusive of GST)
        gst_rate (float): GST rate as percentage (5, 12, 18, 28)
    
    Returns:
        dict: Contains base amount, GST amount, and total amount
    """
    gst_amount = amount * (gst_rate / 100)
    total = amount + gst_amount
    
    return {
        "base_amount": round(amount, 2),
        "gst_rate": gst_rate,
        "gst_amount": round(gst_amount, 2),
        "total_amount": round(total, 2)
    }


def calculate_gst_inclusive(total_amount, gst_rate):
    """
    Calculate base amount and GST from a GST-inclusive price
    
    Args:
        total_amount (float): Total amount (inclusive of GST)
        gst_rate (float): GST rate as percentage
    
    Returns:
        dict: Contains base amount, GST amount, and total amount
    """
    base_amount = total_amount / (1 + gst_rate / 100)
    gst_amount = total_amount - base_amount
    
    return {
        "base_amount": round(base_amount, 2),
        "gst_rate": gst_rate,
        "gst_amount": round(gst_amount, 2),
        "total_amount": round(total_amount, 2)
    }


def calculate_hsn_tax(product_type, base_price, quantity=1):
    """
    Calculate tax based on common HSN codes (Indian commodity classification)
    
    Args:
        product_type (str): Type of product (e.g., 'medicines', 'food', 'electronics')
        base_price (float): Price per unit
        quantity (int): Quantity of items
    
    Returns:
        dict: Tax calculation details
    """
    hsn_rates = {
        "medicines": 5,
        "food": 5,
        "dairy": 5,
        "electronics": 18,
        "clothing": 5,
        "furniture": 18,
        "jewelry": 5,
        "services": 18,
        "luxury_items": 28
    }
    
    gst_rate = hsn_rates.get(product_type.lower(), 18)
    total_price = base_price * quantity
    result = calculate_gst(total_price, gst_rate)
    result["product_type"] = product_type
    result["quantity"] = quantity
    result["unit_price"] = base_price
    
    return result


def calculate_invoice_gst(items):
    """
    Calculate GST for multiple line items in an invoice
    
    Args:
        items (list): List of dicts with 'description', 'amount', 'gst_rate'
    
    Returns:
        dict: Summary of invoice with totals
    """
    subtotal = 0
    total_gst = 0
    item_details = []
    
    for item in items:
        amount = item.get("amount", 0)
        gst_rate = item.get("gst_rate", 18)
        gst_amt = amount * (gst_rate / 100)
        
        item_details.append({
            "description": item.get("description", "Item"),
            "amount": round(amount, 2),
            "gst_rate": gst_rate,
            "gst_amount": round(gst_amt, 2),
            "total": round(amount + gst_amt, 2)
        })
        
        subtotal += amount
        total_gst += gst_amt
    
    return {
        "items": item_details,
        "subtotal": round(subtotal, 2),
        "total_gst": round(total_gst, 2),
        "grand_total": round(subtotal + total_gst, 2)
    }


def get_gst_info():
    """Get general information about India GST system"""
    return {
        "system": "Goods and Services Tax (GST)",
        "country": "India",
        "standard_rates": [5, 12, 18, 28],
        "effective_date": "July 1, 2017",
        "threshold": "₹40 lakhs annual turnover (general); ₹10 lakhs (special category)",
        "gst_council": "GST Council (headed by Finance Minister)",
        "types": {
            "CGST": "Central GST (collected by Central Government)",
            "SGST": "State GST (collected by State Government)",
            "IGST": "Integrated GST (for interstate transactions)",
            "UTGST": "Union Territory GST"
        },
        "common_rates": {
            "5%": "Food items, medicines, books, newspapers",
            "12%": "Processed food, some textiles, cosmetics",
            "18%": "Electronics, restaurants, telecom, logistics",
            "28%": "Luxury items, high-end cars, tobacco"
        }
    }
