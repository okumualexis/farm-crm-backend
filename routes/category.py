from fastapi import APIRouter, Depends, HTTPException, status
from database.db_connection import get_db
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from utils.jwt_token import verify_access_token
from models.categories import Category, CategoryCreate, CategoryUpdate, CategoryRead
from models.users import User


router = APIRouter(
    prefix="/categories",
    tags=["Category"],
    dependencies=[Depends(verify_access_token)]
)


@router.get("/", response_model=list[CategoryRead])
def get_catrgories(
    db: Session = Depends(get_db), 
    user:User = Depends(verify_access_token)):
    
    if user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Permission denied"
        )
    
    stmt = select(Category)

    result = db.execute(stmt).scalars().all()


    if not result:
        return []
    
    return result




@router.get("/category/{cat_id}", response_model=CategoryRead)
def get_cat_item(
    cat_id: str,
    db: Session = Depends(get_db), 
    user:User = Depends(verify_access_token)):
    
    if user.role != 'admin':
        raise HTTPException(
            status_code=403,
            detail="Permission denied"
        )
    
    stmt = select(Category).where(Category.id == int(cat_id))

    res = db.execute(stmt).scalar_one_or_none()

    if not res:
        return {}
    
    return res


@router.post("/", response_model=CategoryRead)
def add_cat_item(
    item: CategoryCreate,
    db: Session = Depends(get_db), 
    user: User = Depends(verify_access_token)):
    
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Permission forbidden")
    
        
    new_cat_item = Category(**dict(item))
    
    try:

        cat_exist = db.query(Category).filter(Category.type == new_cat_item.type).first()

        if cat_exist:
            raise HTTPException(
                status_code=400,
                detail="Category already exists"
            )

        db.add(new_cat_item)
        db.commit()
        db.refresh(new_cat_item)

        return new_cat_item
    
    except IntegrityError as e:
        raise HTTPException(
            status_code=400,
            detail=f"Error occurred: {repr(e)}"
        )



@router.patch("/update/{id}", response_model=CategoryRead)
def add_cat_item(
    id: str,
    item: CategoryUpdate,
    db: Session = Depends(get_db), 
    user: User = Depends(verify_access_token)):
    
    if user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Permission denied"      
        )
    
    try:
    
        existing_cat = db.query(Category).filter(Category.id == int(id)).first()
        
        if existing_cat:
            if item.name:
                existing_cat.name = item.name
            
            if item.type:
                existing_cat.type = item.type
            
            db.commit()
            db.refresh(existing_cat)

        return existing_cat
    
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"An error occured: {repr(e)}"
        )

@router.delete("/category/{cat_id}")
def delete_cat(cat_id: str, db: Session = Depends(get_db), user: User = Depends(verify_access_token)):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Permission denied")

    cat = db.query(Category).filter(Category.id == int(cat_id)).first()
    if not cat:
        raise HTTPException(status_code=404, detail="Category not found")

    db.delete(cat)
    db.commit()

    return {"message": "Category deleted"}
