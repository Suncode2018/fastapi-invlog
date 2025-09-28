from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Any

# Import schemas ที่เกี่ยวข้อง
from app.schemas.user import User, UserCreate, UserUpdate

# Import CRUD functions สำหรับจัดการข้อมูลใน DB
from app.crud import crud_user

# Import dependency สำหรับสร้าง DB Session
from app.db.session import get_db

# Import dependency สำหรับการยืนยันตัวตน (หัวใจสำคัญ)
from app.api import deps

router = APIRouter()

@router.post("/", response_model=User, status_code=201)
def create_new_user(
    *,
    db: Session = Depends(get_db),
    user_in: UserCreate
) -> Any:
    """
    Create new user.
    Endpoint นี้ไม่ต้องมีการยืนยันตัวตน (public).
    """
    # สามารถเพิ่ม logic ตรวจสอบว่า username ซ้ำหรือไม่ก่อนสร้างได้ที่นี่
    # user = crud_user.get_user_by_username(db, username=user_in.username)
    # if user:
    #     raise HTTPException(
    #         status_code=400,
    #         detail="The user with this username already exists in the system.",
    #     )
    user = crud_user.create_user(db=db, user=user_in)
    return user


@router.get("/", response_model=List[User])
def read_all_users(
    db: Session = Depends(get_db),
    current_user: Any = Depends(deps.get_current_user) # <<< เพิ่มการป้องกัน
) -> Any:
    """
    Retrieve all users.
    Endpoint นี้ต้องการ Token ที่ถูกต้องในการเข้าถึง.
    """
    users = crud_user.get_all_users(db=db)
    return users


@router.get("/{user_id}", response_model=User)
def read_user_by_id(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: Any = Depends(deps.get_current_user) # <<< เพิ่มการป้องกัน
) -> Any:
    """
    Get user by ID.
    Endpoint นี้ต้องการ Token ที่ถูกต้องในการเข้าถึง.
    """
    user = crud_user.get_user_by_id(db=db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # (Optional) สามารถเพิ่ม Logic ตรวจสอบสิทธิ์ เช่น ให้ดูได้เฉพาะข้อมูลตัวเอง
    # if user.username != current_user.username:
    #     raise HTTPException(status_code=403, detail="Not enough permissions")

    return user


@router.put("/{user_id}", response_model=User)
def update_existing_user(
    *,
    db: Session = Depends(get_db),
    user_id: int,
    user_in: UserUpdate,
    current_user: Any = Depends(deps.get_current_user) # <<< เพิ่มการป้องกัน
) -> Any:
    """
    Update a user.
    Endpoint นี้ต้องการ Token ที่ถูกต้องในการเข้าถึง.
    """
    user = crud_user.get_user_by_id(db=db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # (Optional) สามารถเพิ่ม Logic ตรวจสอบสิทธิ์ เช่น ให้แก้ได้เฉพาะข้อมูลตัวเอง
    # if user.username != current_user.username:
    #     raise HTTPException(status_code=403, detail="Not enough permissions")
    
    updated_user = crud_user.update_user(db=db, user_id=user_id, user=user_in)
    return updated_user


@router.delete("/{user_id}")
def delete_existing_user(
    *,
    db: Session = Depends(get_db),
    user_id: int,
    current_user: Any = Depends(deps.get_current_user) # <<< เพิ่มการป้องกัน
) -> Any:
    """
    Delete a user.
    Endpoint นี้ต้องการ Token ที่ถูกต้องในการเข้าถึง.
    """
    user = crud_user.get_user_by_id(db=db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # (Optional) สามารถเพิ่ม Logic ตรวจสอบสิทธิ์ เช่น ให้ admin เท่านั้นที่ลบได้
    # if current_user.user_type != 'admin':
    #     raise HTTPException(status_code=403, detail="Not enough permissions")
        
    result = crud_user.delete_user(db=db, user_id=user_id)
    return {"message": result.Result}

######################################################################
# # /app/api/endpoints/users.py

# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.orm import Session
# from typing import List, Any

# from app.schemas.user import User, UserCreate, UserUpdate
# from app.crud import crud_user
# from app.db.session import get_db

# router = APIRouter()

# @router.post("/", response_model=User, status_code=201)
# def create_new_user(
#     *,
#     db: Session = Depends(get_db),
#     user_in: UserCreate
# ) -> Any:
#     """
#     Create new user.
#     """
#     user = crud_user.create_user(db=db, user=user_in)
#     return user

# @router.get("/", response_model=List[User])
# def read_all_users(
#     db: Session = Depends(get_db)
# ) -> Any:
#     """
#     Retrieve all users.
#     """
#     users = crud_user.get_all_users(db=db)
#     return users

# @router.get("/{user_id}", response_model=User)
# def read_user_by_id(
#     user_id: int,
#     db: Session = Depends(get_db)
# ) -> Any:
#     """
#     Get user by ID.
#     """
#     user = crud_user.get_user_by_id(db=db, user_id=user_id)
#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")
#     return user

# @router.put("/{user_id}", response_model=User)
# def update_existing_user(
#     *,
#     db: Session = Depends(get_db),
#     user_id: int,
#     user_in: UserUpdate
# ) -> Any:
#     """
#     Update a user.
#     """
#     user = crud_user.get_user_by_id(db=db, user_id=user_id)
#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")
#     updated_user = crud_user.update_user(db=db, user_id=user_id, user=user_in)
#     return updated_user

# @router.delete("/{user_id}")
# def delete_existing_user(
#     *,
#     db: Session = Depends(get_db),
#     user_id: int
# ) -> Any:
#     """
#     Delete a user.
#     """
#     user = crud_user.get_user_by_id(db=db, user_id=user_id)
#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")
#     result = crud_user.delete_user(db=db, user_id=user_id)
#     return {"message": result.Result}