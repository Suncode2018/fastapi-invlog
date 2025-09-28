# # /app/crud/crud_user.py
# /app/crud/crud_user.py
from sqlalchemy.orm import Session
from sqlalchemy import text
from passlib.context import CryptContext

from app.schemas.user import UserCreate, UserUpdate

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    return pwd_context.hash(password)

def get_user_by_id(db: Session, user_id: int):
    stmt = text("EXEC spUsersWH @Param = 'readUserById', @id = :id")
    result = db.execute(stmt, {"id": user_id}).fetchone()
    return result

def get_all_users(db: Session):
    stmt = text("EXEC spUsersWH @Param = 'readAllUsers'")
    result = db.execute(stmt).fetchall()
    return result

def get_user_by_username(db: Session, username: str):
    stmt = text("EXEC spUsersWH @Param = 'readUserByUsername', @username = :username")
    result = db.execute(stmt, {"username": username}).fetchone()
    return result

def create_user(db: Session, user: UserCreate):
    hashed_password = hash_password(user.password)
    stmt = text("""
        EXEC spUsersWH 
            @Param = 'createUser', 
            @username = :username, 
            @password_hash = :password_hash, 
            @user_type = :user_type, 
            @status = :status,
            @wh = :wh  -- <<< เพิ่มพารามิเตอร์
    """)
    params = {
        "username": user.username,
        "password_hash": hashed_password,
        "user_type": user.user_type,
        "status": user.status,
        "wh": user.wh  # <<< เพิ่มค่า wh จาก input
    }
    result = db.execute(stmt, params).fetchone()
    db.commit()
    return result

def update_user(db: Session, user_id: int, user: UserUpdate):
    stmt = text("""
        EXEC spUsersWH 
            @Param = 'updateUser',
            @id = :id,
            @username = :username,
            @user_type = :user_type,
            @status = :status,
            @wh = :wh  -- <<< เพิ่มพารามิเตอร์
    """)
    params = {
        "id": user_id,
        "username": user.username,
        "user_type": user.user_type,
        "status": user.status,
        "wh": user.wh  # <<< เพิ่มค่า wh จาก input
    }
    result = db.execute(stmt, params).fetchone()
    db.commit()
    return result

def delete_user(db: Session, user_id: int):
    stmt = text("EXEC spUsersWH @Param = 'deleteUser', @id = :id")
    result = db.execute(stmt, {"id": user_id}).fetchone()
    db.commit()
    return result


#########################################################################

# from sqlalchemy.orm import Session
# from sqlalchemy import text
# from passlib.context import CryptContext

# from app.schemas.user import UserCreate, UserUpdate

# # Setup password hashing
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# def hash_password(password: str):
#     return pwd_context.hash(password)

# def get_user_by_id(db: Session, user_id: int):
#     stmt = text("EXEC spUsersWH @Param = 'readUserById', @id = :id")
#     result = db.execute(stmt, {"id": user_id}).fetchone()
#     return result

# def get_all_users(db: Session):
#     stmt = text("EXEC spUsersWH @Param = 'readAllUsers'")
#     result = db.execute(stmt).fetchall()
#     return result

# def create_user(db: Session, user: UserCreate):
#     hashed_password = hash_password(user.password)
#     stmt = text("""
#         EXEC spUsersWH 
#             @Param = 'createUser', 
#             @username = :username, 
#             @password_hash = :password_hash, 
#             @user_type = :user_type, 
#             @status = :status
#     """)
#     params = {
#         "username": user.username,
#         "password_hash": hashed_password,
#         "user_type": user.user_type,
#         "status": user.status
#     }
#     result = db.execute(stmt, params).fetchone()
#     db.commit()
#     return result

# def update_user(db: Session, user_id: int, user: UserUpdate):
#     stmt = text("""
#         EXEC spUsersWH 
#             @Param = 'updateUser',
#             @id = :id,
#             @username = :username,
#             @user_type = :user_type,
#             @status = :status
#     """)
#     params = {
#         "id": user_id,
#         "username": user.username,
#         "user_type": user.user_type,
#         "status": user.status
#     }
#     result = db.execute(stmt, params).fetchone()
#     db.commit()
#     return result

# def delete_user(db: Session, user_id: int):
#     stmt = text("EXEC spUsersWH @Param = 'deleteUser', @id = :id")
#     result = db.execute(stmt, {"id": user_id}).fetchone()
#     db.commit()
#     return result

# def get_user_by_username(db: Session, username: str):
#     stmt = text("EXEC spUsersWH @Param = 'readUserByUsername', @username = :username")
#     result = db.execute(stmt, {"username": username}).fetchone()
#     return result