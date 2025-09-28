# /app/core/config.py

from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import computed_field
from urllib.parse import quote_plus



# สร้าง Path ไปยังไดเรกทอรีรากของโปรเจกต์ (ไปที่ ../.. จากไฟล์นี้)
# Path(__file__) คือตำแหน่งของไฟล์ config.py นี้
# .parent.parent จะถอยขึ้นไป 2 ระดับ (/core -> /app -> /your_project)
PROJECT_DIR = Path(__file__).resolve().parent.parent.parent
BASE_DIR = PROJECT_DIR


class Settings(BaseSettings):
    # อ่านค่าจาก .env
    DB_SERVER: str
    DB_DATABASE: str
    DB_USERNAME: str
    DB_PASSWORD: str
    DB_DRIVER: str = "ODBC Driver 17 for SQL Server"

    # === เพิ่มส่วนนี้ ===
    # JWT Settings
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    # ==================

    # เพิ่ม print statement เพื่อ Debug
    def __init__(self, **values):
        super().__init__(**values)
        print("--- Settings loaded successfully ---")
        print(f"Attempting to connect to server: {self.DB_SERVER}")
        print("----------------------------------")


    @computed_field
    @property
    def DATABASE_URL(self) -> str:
        """
        สร้าง Connection String สำหรับ SQLAlchemy โดยอัตโนมัติจากตัวแปร .env
        """
        password = quote_plus(self.DB_PASSWORD)
        return (
            f"mssql+pyodbc://{self.DB_USERNAME}:{password}@"
            f"{self.DB_SERVER}/{self.DB_DATABASE}?"
            f"driver={self.DB_DRIVER.replace(' ', '+')}"
        )

    # **ส่วนที่แก้ไข**
    # ระบุ Path ไปยังไฟล์ .env โดยตรงและแน่นอน
    model_config = SettingsConfigDict(env_file=f"{BASE_DIR}/.env")

# สร้าง instance ของ settings
settings = Settings()


#######################################
# # /app/core/config.py

# from pydantic_settings import BaseSettings, SettingsConfigDict
# from pydantic import computed_field
# from urllib.parse import quote_plus

# class Settings(BaseSettings):
#     # อ่านค่าจาก .env
#     DB_SERVER: str
#     DB_DATABASE: str
#     DB_USERNAME: str
#     DB_PASSWORD: str
#     DB_DRIVER: str = "ODBC Driver 17 for SQL Server" # ใส่ค่าเริ่มต้นไว้

#     @computed_field
#     @property
#     def DATABASE_URL(self) -> str:
#         """
#         สร้าง Connection String สำหรับ SQLAlchemy โดยอัตโนมัติจากตัวแปร .env
#         """
#         # ใช้ quote_plus เพื่อ handle อักขระพิเศษในรหัสผ่านอย่างปลอดภัย
#         password = quote_plus(self.DB_PASSWORD)
        
#         # ประกอบร่างเป็น DATABASE_URL ที่สมบูรณ์
#         return (
#             f"mssql+pyodbc://{self.DB_USERNAME}:{password}@"
#             f"{self.DB_SERVER}/{self.DB_DATABASE}?"
#             f"driver={self.DB_DRIVER.replace(' ', '+')}"
#         )

#     # ระบุตำแหน่งไฟล์ .env ที่ถูกต้อง (เทียบจากตำแหน่งที่รัน uvicorn)
#     # model_config = SettingsConfigDict(env_file=".env")
#     model_config = SettingsConfigDict(env_file=".env")

# # สร้าง instance ของ settings เพื่อนำไปใช้ในส่วนอื่นๆ ของแอปพลิเคชัน
# settings = Settings()


# ############################
# # # /app/core/config.py

# # from pydantic_settings import BaseSettings, SettingsConfigDict

# # class Settings(BaseSettings):
# #     DATABASE_URL: str

# #     model_config = SettingsConfigDict(env_file="../.env") # ระบุตำแหน่ง .env เทียบกับ main.py

# # settings = Settings()