from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import joinedload

from database.db_connection import get_db
from sqlalchemy.orm import Session
from utils.jwt_token import verify_access_token
from models.expenses import Expense, ExpenseCreate, ExpenseRead
from models.users import User
from models.categories import Category

router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"],
    dependencies=[Depends(verify_access_token)]
)

@router.get("", response_model=list[ExpenseRead])
def get_expenses(
    db: Session = Depends(get_db),
    user: User = Depends(verify_access_token)):

    if user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Permission denied"
        )
    
    result = db.query(Expense).options(
        joinedload(Expense.user),
        joinedload(Expense.category)
    ).all()

    if not result:
        raise HTTPException(
            status_code=404,
            detail="No records found"
        )
    
    return result


@router.get("/{id}", response_model=ExpenseRead)
def get_single_expense(
    id: str,
    db: Session = Depends(get_db),
    user: User = Depends(verify_access_token)
):
   if user.role != "admin":
       raise HTTPException(
           status_code=403,
           detail="Permission denied"
       ) 
   
   res = db.query(Expense).filter((Expense.id == int(id))).first()
   
   if not res:
      raise HTTPException(
          status_code=404,
          detail="No record found"
      )
   
   return res

@router.post("",)
def add_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db),
    user: User = Depends(verify_access_token)):

    if user.role != "admin":
        raise HTTPException(
           status_code=403,
           detail="Permission denied"
       ) 
    
    recorder = db.query(User).filter((User.id == user.id)).first()
    category = db.query(Category).filter(
        (Category.name == expense.category_name) &
        (Category.type == expense.category_type)).first()
    
    new_expense = Expense(
        amount = expense.amount,
        description = expense.description,
        category_id = category.id,
        user_id = recorder.id
    )

    try:
        db.add(new_expense)
        db.commit()
        db.refresh(new_expense)

        return {"message":"records saved successfully"}
    
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Error occurred: {repr(e)}"
        )


@router.patch("/update/{id}", response_model=ExpenseRead)
def update_expense(id:str):
    pass

@router.delete("/delete/{id}")
def remove_expense(id:str, user: User = Depends(verify_access_token), db: Session = Depends(get_db)):
    if user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Permission denied"
        )

    item = db.query(Expense).filter((Expense.id == int(id))).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="No record found"
        )

    db.delete(item)
    db.commit()

    return {"message":"records deleted successfully"}

