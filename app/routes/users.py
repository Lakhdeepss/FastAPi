from fastapi import FastAPI, Depends, HTTPException, status,APIRouter
from pydantic import BaseModel, EmailStr    
from sqlalchemy.orm import Session
from .. import models, utils,schemas
from ..database import get_db



router = APIRouter(
    prefix="/users",
)

@router.get("/", response_model=list[schemas.UserOut])
def get_all_users(db: Session = Depends(get_db)):
    users = db.query(models.User).all()
    if not users:
        raise HTTPException(status_code=404, detail="No users found")
    return users

@router.get("/{id}",response_model=schemas.UserOut)
def get_users(id:int,db: Session=Depends(get_db)):
    users = db.query(models.User).filter(models.User.id == id).first()
    if not users:
        return HTTPException(status_code=404, detail="User not found")
    return users

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate,db: Session=Depends(get_db)):

    # Hash the password - user.password
    hashed_password= utils.hash(user.password)
    user.password = hashed_password
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user