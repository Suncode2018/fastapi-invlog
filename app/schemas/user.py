# # /app/schemas/user.py
# /app/schemas/user.py
from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Properties to receive via API on creation
class UserCreate(BaseModel):
    username: str
    password: str
    user_type: str
    status: str
    wh: str  # <<< เพิ่มฟิลด์ใหม่ที่จำเป็นตอนสร้าง

# Properties to receive via API on update
class UserUpdate(BaseModel):
    username: Optional[str] = None
    user_type: Optional[str] = None
    status: Optional[str] = None
    wh: Optional[str] = None # <<< เพิ่มฟิลด์ใหม่ที่สามารถอัปเดตได้

# Properties shared by models stored in DB
class UserInDBBase(BaseModel):
    id: int
    username: str
    user_type: str
    status: str
    wh: str # <<< เพิ่มฟิลด์ใหม่ในโมเดลพื้นฐาน
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

# Properties to return to client
class User(UserInDBBase):
    pass

####################################################################

# from pydantic import BaseModel
# from datetime import datetime
# from typing import Optional

# # Properties to receive via API on creation
# class UserCreate(BaseModel):
#     username: str
#     password: str  # รับ password เป็น plain text แล้วไป hash ใน backend
#     user_type: str
#     status: str

# # Properties to receive via API on update
# class UserUpdate(BaseModel):
#     username: Optional[str] = None
#     user_type: Optional[str] = None
#     status: Optional[str] = None

# # Properties shared by models stored in DB
# class UserInDBBase(BaseModel):
#     id: int
#     username: str
#     user_type: str
#     status: str
#     created_at: Optional[datetime] = None
#     updated_at: Optional[datetime] = None
    
#     class Config:
#         from_attributes = True # for pydantic v2
#         # orm_mode = True # for pydantic v1

# # Properties to return to client
# class User(UserInDBBase):
#     pass