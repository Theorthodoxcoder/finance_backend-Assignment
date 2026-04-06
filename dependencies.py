from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import models

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Simulated logged-in user (first user)
def get_current_user(db: Session = Depends(get_db)):
    user = db.query(models.User).first()

    if not user:
        raise HTTPException(status_code=404, detail="No user found")

    if user.is_active == 0:
        raise HTTPException(status_code=403, detail="User inactive")

    return user


# Role checker
def require_role(allowed_roles: list):
    def checker(user: models.User = Depends(get_current_user)):
        if user.role.lower() not in [r.lower() for r in allowed_roles]:
            raise HTTPException(status_code=403, detail="Access denied")
        return user
    return checker