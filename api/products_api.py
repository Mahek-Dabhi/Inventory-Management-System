# Product API endpoints
from fastapi import APIRouter, HTTPException
from database import products_collection
from models import Product, ProductUpdate
from services.product_service import check_low_stock
from services.audit_service import log_action

router = APIRouter(prefix="/products", tags=["Products"])

# Create product
@router.post("/")
def create_product(product: Product):
    """Create a new product"""
    # Check if product_id already exists
    if products_collection.find_one({"product_id": product.product_id}):
        raise HTTPException(status_code=400, detail="Product ID already exists")
    
    product_dict = product.dict()
    product_dict["low_stock"] = check_low_stock(product.quantity)
    
    products_collection.insert_one(product_dict)
    
    log_action("CREATE_PRODUCT", f"Created product {product.name}")
    
    return {"message": "Product created", "product": product_dict}

# Get all products
@router.get("/")
def get_all_products():
    """Get all products"""
    products = list(products_collection.find({}, {"_id": 0}))
    
    # Update low_stock status
    for product in products:
        product["low_stock"] = check_low_stock(product["quantity"])
    
    return {"products": products}

# Get product by ID
@router.get("/{product_id}")
def get_product(product_id: str):
    """Get a single product by product_id"""
    product = products_collection.find_one({"product_id": product_id}, {"_id": 0})
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    product["low_stock"] = check_low_stock(product["quantity"])
    
    return {"product": product}

# Update product
@router.put("/{product_id}")
def update_product(product_id: str, product_update: ProductUpdate):
    """Update product details"""
    # Check if product exists
    if not products_collection.find_one({"product_id": product_id}):
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Get only non-null fields
    update_data = {k: v for k, v in product_update.dict().items() if v is not None}
    
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")
    
    # Update low_stock if quantity changed
    if "quantity" in update_data:
        update_data["low_stock"] = check_low_stock(update_data["quantity"])
    
    products_collection.update_one(
        {"product_id": product_id},
        {"$set": update_data}
    )
    
    log_action("UPDATE_PRODUCT", f"Updated product {product_id}")
    
    return {"message": "Product updated", "updated_fields": update_data}

# Delete product
@router.delete("/{product_id}")
def delete_product(product_id: str):
    """Delete a product"""
    result = products_collection.delete_one({"product_id": product_id})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Product not found")
    
    log_action("DELETE_PRODUCT", f"Deleted product {product_id}")
    
    return {"message": "Product deleted"}

# Search products
@router.get("/search/{query}")
def search_products(query: str):
    """Search products by name or product_id"""
    # Search in name or product_id
    products = list(products_collection.find({
        "$or": [
            {"name": {"$regex": query, "$options": "i"}},
            {"product_id": {"$regex": query, "$options": "i"}}
        ]
    }, {"_id": 0}))
    
    # Update low_stock status
    for product in products:
        product["low_stock"] = check_low_stock(product["quantity"])
    
    return {"products": products, "count": len(products)}