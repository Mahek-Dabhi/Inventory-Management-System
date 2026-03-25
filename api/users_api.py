# User authentication API
from fastapi import APIRouter, HTTPException
from database import users_collection
from models import UserLogin, UserCreate
import bcrypt
from services.audit_service import log_action

router = APIRouter(prefix="/users", tags=["Users"])

# Register user
@router.post("/register")
def register_user(user: UserCreate):
    """Register a new user"""
    try:
        # Validate username
        if not user.username or len(user.username.strip()) < 3:
            raise HTTPException(status_code=400, detail="Username must be at least 3 characters long")
        
        # Validate password length
        if not user.password or len(user.password) < 4:
            raise HTTPException(status_code=400, detail="Password must be at least 4 characters long")
        
        if len(user.password) > 72:
            raise HTTPException(status_code=400, detail="Password cannot be longer than 72 characters")
        
        # Check if username exists
        existing_user = users_collection.find_one({"username": user.username.strip()})
        if existing_user:
            raise HTTPException(status_code=400, detail="Username already exists")
        
        # Hash password using bcrypt directly
        try:
            # Convert password to bytes
            password_bytes = user.password.encode('utf-8')
            
            # Generate salt and hash
            salt = bcrypt.gensalt()
            hashed_password = bcrypt.hashpw(password_bytes, salt)
            
            # Convert bytes to string for storage
            hashed_password_str = hashed_password.decode('utf-8')
            
        except Exception as hash_error:
            print(f"Hashing error: {str(hash_error)}")
            print(f"Password length: {len(user.password)}")
            raise HTTPException(status_code=500, detail="Error processing password. Please try a different password.")
        
        user_dict = {
            "username": user.username.strip(),
            "password": hashed_password_str,
            "email": user.email.strip() if user.email else ""
        }
        
        # Insert user
        result = users_collection.insert_one(user_dict)
        
        if result.inserted_id:
            log_action("USER_REGISTER", f"User {user.username} registered")
            return {"message": "User registered successfully", "username": user.username.strip()}
        else:
            raise HTTPException(status_code=500, detail="Failed to register user")
            
    except HTTPException:
        raise
    except Exception as e:
        print(f"Registration error: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Registration error: {str(e)}")

# Login user
@router.post("/login")
def login_user(user: UserLogin):
    """Login user"""
    try:
        # Validate input
        if not user.username or not user.password:
            raise HTTPException(status_code=400, detail="Username and password are required")
        
        # Find user
        db_user = users_collection.find_one({"username": user.username.strip()})
        
        if not db_user:
            raise HTTPException(status_code=401, detail="Invalid username or password")
        
        # Verify password
        try:
            # Convert to bytes
            password_bytes = user.password.encode('utf-8')
            stored_password = db_user["password"].encode('utf-8')
            
            # Check password
            if not bcrypt.checkpw(password_bytes, stored_password):
                raise HTTPException(status_code=401, detail="Invalid username or password")
                
        except HTTPException:
            raise
        except Exception as verify_error:
            print(f"Verification error: {str(verify_error)}")
            raise HTTPException(status_code=401, detail="Invalid username or password")
        
        log_action("USER_LOGIN", f"User {user.username} logged in")
        
        return {"message": "Login successful", "username": user.username.strip()}
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Login error: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Login error: {str(e)}")

# Get all users (for debugging - remove in production)
@router.get("/all")
def get_all_users():
    """Get all users (without passwords)"""
    users = list(users_collection.find({}, {"_id": 0, "password": 0}))
    return {"users": users, "total": len(users)}

# Delete user (for testing)
@router.delete("/{username}")
def delete_user(username: str):
    """Delete a user"""
    result = users_collection.delete_one({"username": username.strip()})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="User not found")
    
    log_action("USER_DELETE", f"User {username} deleted")
    
    return {"message": "User deleted successfully"}

# Check if username exists
@router.get("/check/{username}")
def check_username(username: str):
    """Check if username is available"""
    existing_user = users_collection.find_one({"username": username.strip()})
    return {"available": existing_user is None}