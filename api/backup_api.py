# Backup API endpoints
from fastapi import APIRouter
from database import (
    products_collection, 
    categories_collection, 
    suppliers_collection,
    purchases_collection, 
    sales_collection, 
    users_collection,
    audit_collection
)
import json
from datetime import datetime

router = APIRouter(prefix="/backup", tags=["Backup"])

# Export database to JSON
@router.get("/export")
def export_database():
    """Export entire database to JSON"""
    
    # Get all collections data
    backup_data = {
        "export_timestamp": datetime.utcnow().isoformat(),
        "products": list(products_collection.find({}, {"_id": 0})),
        "categories": list(categories_collection.find({}, {"_id": 0})),
        "suppliers": list(suppliers_collection.find({}, {"_id": 0})),
        "purchases": list(purchases_collection.find({}, {"_id": 0})),
        "sales": list(sales_collection.find({}, {"_id": 0})),
        "users": list(users_collection.find({}, {"_id": 0, "password": 0})),  # Exclude passwords
        "audit_logs": list(audit_collection.find({}, {"_id": 0}))
    }
    
    # Count totals
    counts = {
        "total_products": len(backup_data["products"]),
        "total_categories": len(backup_data["categories"]),
        "total_suppliers": len(backup_data["suppliers"]),
        "total_purchases": len(backup_data["purchases"]),
        "total_sales": len(backup_data["sales"]),
        "total_users": len(backup_data["users"]),
        "total_audit_logs": len(backup_data["audit_logs"])
    }
    
    backup_data["counts"] = counts
    
    return backup_data