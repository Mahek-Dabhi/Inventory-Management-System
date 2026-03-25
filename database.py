# MongoDB connection setup
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
import sys

# MongoDB connection URL
MONGO_URL = "mongodb://localhost:27017/"
DATABASE_NAME = "inventory_db"

try:
    # Create MongoDB client with timeout
    client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=5000)
    
    # Test connection
    client.admin.command('ping')
    print("✓ MongoDB connection successful!")
    
    # Get database
    db = client[DATABASE_NAME]
    
    # Collection references
    products_collection = db["products"]
    categories_collection = db["categories"]
    suppliers_collection = db["suppliers"]
    purchases_collection = db["purchases"]
    sales_collection = db["sales"]
    users_collection = db["users"]
    audit_collection = db["audit"]
    
    # Create unique indexes
    products_collection.create_index("product_id", unique=True)
    users_collection.create_index("username", unique=True)
    
    print("✓ Database collections initialized!")
    
except (ConnectionFailure, ServerSelectionTimeoutError) as e:
    print("=" * 60)
    print("❌ ERROR: Cannot connect to MongoDB!")
    print("=" * 60)
    print("Please make sure MongoDB is running:")
    print("  - Install MongoDB: https://www.mongodb.com/try/download/community")
    print("  - Start MongoDB service")
    print("  - Windows: Run 'mongod' or start MongoDB service")
    print("  - Linux/Mac: sudo systemctl start mongod")
    print("=" * 60)
    sys.exit(1)
except Exception as e:
    print(f"❌ Database error: {e}")
    sys.exit(1)