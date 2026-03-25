# Main application - RUN THIS FILE ONLY
# Command: uvicorn main:app --reload

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import os

# Import all API routers
from api import (
    products_api,
    sales_api,
    purchase_api,
    supplier_api,
    category_api,
    users_api,
    reports_api,
    audit_api,
    backup_api
)

# Create FastAPI app
app = FastAPI(
    title="Inventory Management System",
    description="Complete inventory system with sales, purchases, and reporting",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")

# Helper function to serve HTML files
def serve_html_file(filename):
    """Read and return HTML file content"""
    try:
        filepath = os.path.join("templates", filename)
        with open(filepath, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(
            content=f"<h1>Error 404</h1><p>File '{filename}' not found</p>",
            status_code=404
        )
    except Exception as e:
        return HTMLResponse(
            content=f"<h1>Error</h1><p>{str(e)}</p>",
            status_code=500
        )

# API Status endpoint
@app.get("/api/status")
def api_status():
    """API status endpoint"""
    return {
        "status": "online",
        "message": "Inventory Management System API",
        "version": "1.0.0"
    }

# Include all API routers
app.include_router(products_api.router)
app.include_router(category_api.router)
app.include_router(supplier_api.router)
app.include_router(purchase_api.router)
app.include_router(sales_api.router)
app.include_router(users_api.router)
app.include_router(reports_api.router)
app.include_router(audit_api.router)
app.include_router(backup_api.router)

# Serve HTML pages
@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve the main page"""
    return serve_html_file("index.html")

@app.get("/login.html", response_class=HTMLResponse)
async def login_page():
    """Serve login page"""
    return serve_html_file("login.html")

@app.get("/dashboard.html", response_class=HTMLResponse)
async def dashboard_page():
    """Serve dashboard page"""
    return serve_html_file("dashboard.html")

@app.get("/products.html", response_class=HTMLResponse)
async def products_page():
    """Serve products page"""
    return serve_html_file("products.html")

@app.get("/sales.html", response_class=HTMLResponse)
async def sales_page():
    """Serve sales page"""
    return serve_html_file("sales.html")

@app.get("/purchase.html", response_class=HTMLResponse)
async def purchase_page():
    """Serve purchase page"""
    return serve_html_file("purchase.html")

@app.get("/suppliers.html", response_class=HTMLResponse)
async def suppliers_page():
    """Serve suppliers page"""
    return serve_html_file("suppliers.html")

@app.get("/categories.html", response_class=HTMLResponse)
async def categories_page():
    """Serve categories page"""
    return serve_html_file("categories.html")

@app.get("/reports.html", response_class=HTMLResponse)
async def reports_page():
    """Serve reports page"""
    return serve_html_file("reports.html")

@app.get("/test_registration.html", response_class=HTMLResponse)
async def test_page():
    """Serve test registration page"""
    try:
        with open("test_registration.html", "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(content="<h1>Test page not found</h1>", status_code=404)

# Run instructions
if __name__ == "__main__":
    import uvicorn
    print("=" * 60)
    print("🚀 Starting Inventory Management System")
    print("=" * 60)
    print("📚 API Documentation: http://localhost:8000/docs")
    print("🌐 Frontend: http://localhost:8000")
    print("🔐 Login: http://localhost:8000/login.html")
    print("=" * 60)
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)