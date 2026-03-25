# Sales business logic
from database import sales_collection
from services.product_service import update_product_quantity, get_product_by_id
from services.audit_service import log_action
from datetime import datetime

def process_sale(product_id, quantity, sale_price, customer_name=""):
    """Process a sale and update stock"""
    # Check if product exists
    product = get_product_by_id(product_id)
    if not product:
        return {"error": "Product not found"}
    
    # Check if enough stock
    if product["quantity"] < quantity:
        return {"error": "Insufficient stock"}
    
    # Update product quantity
    new_quantity = update_product_quantity(product_id, -quantity)
    
    # Record sale
    sale_data = {
        "product_id": product_id,
        "product_name": product["name"],
        "quantity": quantity,
        "sale_price": sale_price,
        "total_amount": quantity * sale_price,
        "customer_name": customer_name,
        "timestamp": datetime.utcnow()
    }
    
    result = sales_collection.insert_one(sale_data)
    sale_data["_id"] = str(result.inserted_id)
    
    # Log action
    log_action("SALE", f"Sold {quantity} units of {product['name']}")
    
    return sale_data