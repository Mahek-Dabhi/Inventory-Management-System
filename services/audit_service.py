# Audit logging service
from database import audit_collection
from datetime import datetime

def log_action(action, details, user="system"):
    """Log an action to audit trail"""
    audit_entry = {
        "action": action,
        "details": details,
        "user": user,
        "timestamp": datetime.utcnow()
    }
    audit_collection.insert_one(audit_entry)
    return audit_entry