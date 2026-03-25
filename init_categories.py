# Initialize default categories for the inventory system
from database import categories_collection
from datetime import datetime

# Default categories for a shopping app
DEFAULT_CATEGORIES = [
    {"name": "Electronics", "description": "Electronic devices and gadgets"},
    {"name": "Accessories", "description": "Phone cases, chargers, cables, etc."},
    {"name": "Mobile Phones", "description": "Smartphones and feature phones"},
    {"name": "Laptops & Computers", "description": "Laptops, desktops, and computer parts"},
    {"name": "Audio", "description": "Headphones, speakers, earbuds"},
    {"name": "Cameras", "description": "Digital cameras and accessories"},
    {"name": "Gaming", "description": "Gaming consoles and accessories"},
    {"name": "Wearables", "description": "Smartwatches and fitness trackers"},
    {"name": "Home Appliances", "description": "Kitchen and home appliances"},
    {"name": "TV & Entertainment", "description": "Televisions and entertainment systems"},
    {"name": "Networking", "description": "Routers, modems, network devices"},
    {"name": "Storage", "description": "Hard drives, SSDs, memory cards"},
    {"name": "Office Supplies", "description": "Printers, scanners, office equipment"},
    {"name": "Smart Home", "description": "Smart lights, security cameras, IoT devices"},
    {"name": "Power & Cables", "description": "Power banks, adapters, cables"},
    {"name": "Fashion", "description": "Clothing and fashion accessories"},
    {"name": "Beauty & Health", "description": "Beauty products and health items"},
    {"name": "Sports & Fitness", "description": "Sports equipment and fitness gear"},
    {"name": "Books & Stationery", "description": "Books, notebooks, pens"},
    {"name": "Toys & Games", "description": "Toys, board games, puzzles"},
    {"name": "Groceries", "description": "Food and grocery items"},
    {"name": "Home & Kitchen", "description": "Home decor and kitchen items"},
    {"name": "Baby Products", "description": "Baby care and products"},
    {"name": "Pet Supplies", "description": "Pet food and accessories"},
    {"name": "Others", "description": "Miscellaneous items"}
]

def initialize_categories():
    """Initialize database with default categories"""
    print("=" * 60)
    print("🏷️  Initializing Default Categories")
    print("=" * 60)
    
    added = 0
    skipped = 0
    
    for category in DEFAULT_CATEGORIES:
        # Check if category already exists
        existing = categories_collection.find_one({"name": category["name"]})
        
        if existing:
            print(f"⏭️  Skipped: {category['name']} (already exists)")
            skipped += 1
        else:
            categories_collection.insert_one(category)
            print(f"✅ Added: {category['name']}")
            added += 1
    
    print("=" * 60)
    print(f"✅ Categories initialized!")
    print(f"   Added: {added}")
    print(f"   Skipped: {skipped}")
    print(f"   Total: {added + skipped}")
    print("=" * 60)

if __name__ == "__main__":
    try:
        initialize_categories()
    except Exception as e:
        print(f"❌ Error: {str(e)}")