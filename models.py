# Request/Response models
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# Product models
class Product(BaseModel):
    name: str
    product_id: str
    category: str
    price: float
    quantity: int
    description: Optional[str] = ""
    image: Optional[str] = None

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None
    description: Optional[str] = None
    image: Optional[str] = None

# Category model
class Category(BaseModel):
    name: str
    description: Optional[str] = ""

# Supplier model
class Supplier(BaseModel):
    name: str
    contact: str
    email: Optional[str] = ""
    address: Optional[str] = ""

# Purchase model
class Purchase(BaseModel):
    product_id: str
    supplier_id: str
    quantity: int
    cost_per_unit: float

# Sale model
class Sale(BaseModel):
    product_id: str
    quantity: int
    sale_price: float
    customer_name: Optional[str] = ""

# User models
class UserLogin(BaseModel):
    username: str
    password: str

class UserCreate(BaseModel):
    username: str
    password: str
    email: Optional[str] = ""