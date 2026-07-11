import pandas as pd
import logging
from sqlalchemy import create_engine, MetaData, Table, Column, String, Float, Boolean, DateTime
from sqlalchemy.dialects.postgresql import insert
from config import Config

class DatabaseLoader:
    def __init__(self):
        # Config dosyasındaki güvenli verilerle veritabanı motorunu başlatma
        self.engine = create_engine(Config.get_db_url())
        self.metadata = MetaData()

        # Veritabanında oluşacak tablonun şemasını (Schema) tam olarak tanımlama
        
        self.books_table = Table(
            'scraped_books', self.metadata,
            Column('title', String, primary_key=True),
            Column('price', Float, nullable=False),
            Column('is_in_stock', Boolean, nullable=False),
            Column('execution_timestamp', DateTime, nullable=False)
        )

    def setup_database(self):
        """
        Eğer 'scraped_books' tablosu veritabanında henüz yoksa, oluşturur.
        Varsa hiçbir şey yapmaz.
        """
        self.metadata.create_all(self.engine)

    def load_data(self, df: pd.DataFrame) -> int:
        """
        Temizlenmiş DataFrame'i alır ve PostgreSQL'e UPSERT mantığıyla yazar.
        """
        if df.empty:
            logging.warning("Veritabanına yüklenecek veri yok.")
            return 0

        self.setup_database()
        
        # DataFrame'i dictionary (sözlük) formatına çevirme
        records = df.to_dict(orient='records')
        inserted_or_updated_count = 0

        # Veritabanı bağlantısını aç (Transaction bloğu)
        with self.engine.begin() as connection:
            for record in records:
                # 1. Normal Insert (Ekleme) ifadesi oluşturma
                stmt = insert(self.books_table).values(record)
                
                # 2. Eğer çakışma (conflict) olursa güncellenecek alanları belirleme 
                update_dict = {
                    'price': stmt.excluded.price,
                    'is_in_stock': stmt.excluded.is_in_stock,
                    'execution_timestamp': stmt.excluded.execution_timestamp
                }
                
                
                upsert_stmt = stmt.on_conflict_do_update(
                    index_elements=['title'], # Çakışmayı Primary Key olan 'title' üzerinden kontrol et
                    set_=update_dict          # Çakışma varsa üstteki dict ile değerleri ez/güncelle
                )

                # Sorguyu çalıştır
                result = connection.execute(upsert_stmt)
                inserted_or_updated_count += result.rowcount

        return len(records)

# Test Bloğu
if __name__ == "__main__":
    # Test için Transformer'dan gelecek formata uygun sahte bir DataFrame oluşturma 
    sample_data = pd.DataFrame([
        {
            'title': 'A Light in the Attic', 
            'price': 51.77, 
            'is_in_stock': True, 
            'execution_timestamp': pd.Timestamp.now()
        }
    ])
    
    loader = DatabaseLoader()
    print("Veritabanına bağlanılıyor ve veri yükleniyor...")
    
    # Not: Bu testin çalışması için Docker (PostgreSQL) container'ının açık olması gerekir
    try:
        loader.load_data(sample_data)
        print("Veri başarıyla veritabanına yüklendi!")
    except Exception as e:
        print(f"HATA: Veritabanına ulaşılamadı. Docker açık mı? Detay: {e}")
        