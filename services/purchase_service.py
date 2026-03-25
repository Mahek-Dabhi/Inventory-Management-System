# Purchase business logic
from database import purchases_collection
from services.product_service import update_product_quantity, get_product_by_id
from services.audit_service import log_action
from datetime import datetime

def process_purchase(product_id, supplier_id, quantity, cost_per_unit):
    """Process a purchase and update stock"""
    # Check if product exists
    product = get_product_by_id(product_id)
    if not product:
        return {"error": "Product not found"}
    
    # Update product quantity
    new_quantity = update_product_quantity(product_id, quantity)
    
    # Record purchase
    purchase_data = {
        "product_id": product_id,
        "product_name": product["name"],
        "supplier_id": supplier_id,
        "quantity": quantity,
        "cost_per_unit": cost_per_unit,
        "total_cost": quantity * cost_per_unit,
        "timestamp": datetime.utcnow()
    }
    
    result = purchases_collection.insert_one(purchase_data)
    purchase_data["_id"] = str(result.inserted_id)
    
    # Log action
    log_action("PURCHASE", f"Purchased {quantity} units of {product['name']}")
    
    return purchase_data