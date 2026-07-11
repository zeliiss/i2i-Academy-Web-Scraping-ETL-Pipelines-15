import os
from dotenv import load_dotenv

# .env dosyasındaki değişkenleri sistem ortam değişkenleri olarak yükler
load_dotenv()

class Config:
    # os.getenv("DEGISKEN_ADI", "DEFAULT_DEGER") mantığıyla çalışır.
    DB_USER = os.getenv("DB_USER", "admin")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "password123")
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_NAME = os.getenv("DB_NAME", "book_catalog")
    
    @classmethod
    def get_db_url(cls) -> str:
        # SQLAlchemy'nin ihtiyaç duyduğu bağlantı cümlesini (Connection String) oluşturur.
        return f"postgresql+psycopg2://{cls.DB_USER}:{cls.DB_PASSWORD}@{cls.DB_HOST}:{cls.DB_PORT}/{cls.DB_NAME}"