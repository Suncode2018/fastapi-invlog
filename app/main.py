# /app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routers
from app.api.endpoints import users, login # <<< เพิ่ม login

app = FastAPI(title="SmartX-Dock API for Inv Log. 2025")

# ... (ส่วน CORS Middleware เหมือนเดิม) ...
# CORS (Cross-Origin Resource Sharing)
origins = [
    "http://localhost",
    "http://localhost:8000",
    "http://localhost:3000", # สำหรับ Frontend (ถ้ามี)
    # เพิ่ม origin ของ frontend อื่นๆ ที่นี่
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"], # อนุญาตทุก methods (GET, POST, etc.)
    allow_headers=["*"], # อนุญาตทุก headers
)

# Include routers
app.include_router(login.router, prefix="/api/v1/login", tags=["Login"]) # <<< เพิ่มบรรทัดนี้
app.include_router(users.router, prefix="/api/v1/users", tags=["UsersWH"])

@app.get("/")
async def read_root():
    return {"message": "Welcome to SmartX-Dock API Inv Log."}


######################################################
# # /app/main.py

# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware

# # Import a router from the endpoints module
# from app.api.endpoints import users

# app = FastAPI(title="SmartX-Dock API for usersWH")

# # CORS (Cross-Origin Resource Sharing)
# origins = [
#     "http://localhost",
#     "http://localhost:8080",
#     "http://localhost:3000", # สำหรับ Frontend (ถ้ามี)
#     # เพิ่ม origin ของ frontend อื่นๆ ที่นี่
# ]

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=origins,
#     allow_credentials=True,
#     allow_methods=["*"], # อนุญาตทุก methods (GET, POST, etc.)
#     allow_headers=["*"], # อนุญาตทุก headers
# )

# # Include the users router
# app.include_router(users.router, prefix="/api/v1/users", tags=["UsersWH"])

# @app.get("/")
# async def read_root():
#     return {"message": "Welcome to SmartX-Dock API"}

#############################################################
# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/")
# async def read_root():
#     return {"message": "Welcome to FastAPI CN xDock API"}