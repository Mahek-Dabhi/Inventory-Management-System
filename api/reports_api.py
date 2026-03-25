# Reports API endpoints
from fastapi import APIRouter
from database import products_collection, sales_collection, purchases_collection
from services.product_service import check_low_stock

router = APIRouter(prefix="/reports", tags=["Reports"])

# Get all products report
@router.get("/products")
def products_report():
    """Get complete products list with stock status"""
    products = list(products_collection.find({}, {"_id": 0}))
    
    # Add low_stock status
    for product in products:
        product["low_stock"] = check_low_stock(product["quantity"])
    
    return {"products": products, "total_products": len(products)}

# Get sales history
@router.get("/sales")
def sales_report():
    """Get complete sales history"""
    sales = list(sales_collection.find({}, {"_id": 0}))
    
    total_revenue = sum(sale["total_amount"] for sale in sales)
    
    return {
        "sales": sales,
        "total_sales": len(sales),
        "total_revenue": total_revenue
    }

# Get purchase history
@router.get("/purchases")
def purchases_report():
    """Get complete purchase history"""
    purchases = list(purchases_collection.find({}, {"_id": 0}))
    
    total_cost = sum(purchase["total_cost"] for purchase in purchases)
    
    return {
        "purchases": purchases,
        "total_purchases": len(purchases),
        "total_cost": total_cost
    }

# Get profit summary
@router.get("/profit")
def profit_summary():
    """Calculate profit summary"""
    # Get total revenue from sales
    sales = list(sales_collection.find({}))
    total_revenue = sum(sale["total_amount"] for sale in sales)
    
    # Get total cost from purchases
    purchases = list(purchases_collection.find({}))
    total_cost = sum(purchase["total_cost"] for purchase in purchases)
    
    # Calculate profit
    profit = total_revenue - total_cost
    
    return {
        "total_revenue": total_revenue,
        "total_cost": total_cost,
        "profit": profit,
        "total_sales": len(sales),
        "total_purchases": len(purchases)
    }

# Get low stock products
@router.get("/low-stock")
def low_stock_report():
    """Get all products with low stock"""
    products = list(products_collection.find({"quantity": {"$lt": 5}}, {"_id": 0}))
    
    return {
        "low_stock_products": products,
        "count": len(products)
    }