# Supplier API endpoints
from fastapi import APIRouter, HTTPException
from database import suppliers_collection
from models import Supplier
from services.audit_service import log_action
from bson import ObjectId

router = APIRouter(prefix="/suppliers", tags=["Suppliers"])

# Create supplier
@router.post("/")
def create_supplier(supplier: Supplier):
    """Create a new supplier"""
    supplier_dict = supplier.dict()
    result = suppliers_collection.insert_one(supplier_dict)
    
    supplier_dict["_id"] = str(result.inserted_id)
    
    log_action("CREATE_SUPPLIER", f"Created supplier {supplier.name}")
    
    return {"message": "Supplier created", "supplier": supplier_dict}

# Get all suppliers
@router.get("/")
def get_all_suppliers():
    """Get all suppliers"""
    suppliers = list(suppliers_collection.find({}))
    
    # Convert ObjectId to string
    for supplier in suppliers:
        supplier["_id"] = str(supplier["_id"])
    
    return {"suppliers": suppliers}

# Get supplier by ID
@router.get("/{supplier_id}")
def get_supplier(supplier_id: str):
    """Get a single supplier by ID"""
    try:
        supplier = suppliers_collection.find_one({"_id": ObjectId(supplier_id)})
    except:
        raise HTTPException(status_code=400, detail="Invalid supplier ID")
    
    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")
    
    supplier["_id"] = str(supplier["_id"])
    
    return {"supplier": supplier}

# Delete supplier
@router.delete("/{supplier_id}")
def delete_supplier(supplier_id: str):
    """Delete a supplier"""
    try:
        result = suppliers_collection.delete_one({"_id": ObjectId(supplier_id)})
    except:
        raise HTTPException(status_code=400, detail="Invalid supplier ID")
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Supplier not found")
    
    log_action("DELETE_SUPPLIER", f"Deleted supplier {supplier_id}")
    
    return {"message": "Supplier deleted"}