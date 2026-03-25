# Product business logic
from database import products_collection

def get_product_by_id(product_id):
    """Get product from database"""
    product = products_collection.find_one({"product_id": product_id}, {"_id": 0})
    return product

def check_low_stock(quantity):
    """Check if stock is low"""
    return quantity < 5

def update_product_quantity(product_id, quantity_change):
    """Update product quantity (positive or negative)"""
    product = get_product_by_id(product_id)
    if not product:
        return None
    
    new_quantity = product["quantity"] + quantity_change
    if new_quantity < 0:
        return None
    
    products_collection.update_one(
        {"product_id": product_id},
        {"$set": {"quantity": new_quantity}}
    )
    return new_quantity