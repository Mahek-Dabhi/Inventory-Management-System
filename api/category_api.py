# Category API endpoints
from fastapi import APIRouter, HTTPException
from database import categories_collection
from models import Category
from services.audit_service import log_action

router = APIRouter(prefix="/categories", tags=["Categories"])

# Create category
@router.post("/")
def create_category(category: Category):
    """Create a new category"""
    # Check if category already exists
    if categories_collection.find_one({"name": category.name}):
        raise HTTPException(status_code=400, detail="Category already exists")
    
    category_dict = category.dict()
    result = categories_collection.insert_one(category_dict)
    
    log_action("CREATE_CATEGORY", f"Created category {category.name}")
    
    return {"message": "Category created", "category": category_dict}

# Get all categories
@router.get("/")
def get_all_categories():
    """Get all categories"""
    categories = list(categories_collection.find({}, {"_id": 0}))
    return {"categories": categories}

# Delete category
@router.delete("/{category_name}")
def delete_category(category_name: str):
    """Delete a category"""
    result = categories_collection.delete_one({"name": category_name})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Category not found")
    
    log_action("DELETE_CATEGORY", f"Deleted category {category_name}")
    
    return {"message": "Category deleted"}