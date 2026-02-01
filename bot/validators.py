def validate_side(side):
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    return side

def validate_order_type(order_type):
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")
    return order_type

def validate_quantity(quantity):
    try:
        q = float(quantity)
        if q <= 0:
            raise ValueError
        return q
    except:
        raise ValueError("Quantity must be a positive number")

def validate_price(price):
    try:
        p = float(price)
        if p <= 0:
            raise ValueError
        return p
    except:
        raise ValueError("Price must be a positive number")
