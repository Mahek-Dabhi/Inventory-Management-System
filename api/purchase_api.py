# Purchase API endpoints
from fastapi import APIRouter, HTTPException
from models import Purchase
from services.purchase_service import process_purchase

router = APIRouter(prefix="/purchases", tags=["Purchases"])

# Create purchase
@router.post("/")
def create_purchase(purchase: Purchase):
    """Create a new purchase and update stock"""
    result = process_purchase(
        purchase.product_id,
        purchase.supplier_id,
        purchase.quantity,
        purchase.cost_per_unit
    )
    
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    
    return {"message": "Purchase recorded and stock updated", "purchase": result}