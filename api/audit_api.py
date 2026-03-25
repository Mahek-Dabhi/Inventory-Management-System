# Audit log API endpoints
from fastapi import APIRouter
from database import audit_collection

router = APIRouter(prefix="/audit", tags=["Audit"])

# Get all audit logs
@router.get("/")
def get_audit_logs():
    """Get all audit logs"""
    logs = list(audit_collection.find({}, {"_id": 0}).sort("timestamp", -1))
    
    return {"audit_logs": logs, "total_logs": len(logs)}

# Get recent audit logs
@router.get("/recent/{limit}")
def get_recent_logs(limit: int = 10):
    """Get recent audit logs"""
    logs = list(audit_collection.find({}, {"_id": 0}).sort("timestamp", -1).limit(limit))
    
    return {"audit_logs": logs}