# Sales API endpoints
from fastapi import APIRouter, HTTPException
from models import Sale
from services.sales_service import process_sale

router = APIRouter(prefix="/sales", tags=["Sales"])

# Create sale
@router.post("/")
def create_sale(sale: Sale):
    """Create a new sale and update stock"""
    result = process_sale(
        sale.product_id,
        sale.quantity,
        sale.sale_price,
        sale.customer_name
    )
    
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    
    return {"message": "Sale recorded and stock updated", "sale": result}