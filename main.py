import logging
from extractor import WebScraper
from transformer import DataTransformer
from loader import DatabaseLoader

# Terminal Log Ayarları 
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def run_etl_pipeline():
    TARGET_URL = "http://books.toscrape.com/"
    
    logging.info("ETL Pipeline başlatılıyor...")

    
    # 1. EXTRACTION (Veri Çekme)
    
    logging.info(f"Hedef URL kazınıyor: {TARGET_URL}")
    scraper = WebScraper(TARGET_URL)
    raw_data = scraper.extract_books()
    extracted_count = len(raw_data)
    
    if extracted_count == 0:
        logging.error("Veri çekilemedi. İnternet bağlantınızı veya URL'yi kontrol edin. İşlem sonlandırılıyor.")
        return
        
    logging.info(f"Extraction Tamamlandı. Çekilen ham satır sayısı: {extracted_count}")

    
    #  TRANSFORMATION (Veri Temizleme)
    
    logging.info("Veri temizleme ve dönüştürme işlemi başlatıldı...")
    transformer = DataTransformer()
    cleaned_df = transformer.clean_data(raw_data)
    transformed_count = len(cleaned_df)
    
    logging.info(f"Transformation Tamamlandı. Temizlenmiş satır sayısı: {transformed_count}")

    
    # LOADING (Veritabanına Yükleme)
  
    logging.info("Veritabanına bağlantı kuruluyor ve veriler yükleniyor (Idempotent)...")
    loader = DatabaseLoader()
    inserted_count = loader.load_data(cleaned_df)

    # 4. EXECUTION SUMMARY 
   
    print("\n" + "="*50)
    print("🚀 ETL PIPELINE EXECUTION SUMMARY")
    print("="*50)
    print(f"Toplam Kazınan Satır (Extracted)   : {extracted_count}")
    print(f"Toplam Temizlenen Satır (Transformed): {transformed_count}")
    print(f"Veritabanına İşlenen Kayıt (Loaded)  : {inserted_count}")
    print("="*50 + "\n")

if __name__ == "__main__":
    run_etl_pipeline()