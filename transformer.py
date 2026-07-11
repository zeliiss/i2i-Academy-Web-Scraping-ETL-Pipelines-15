import pandas as pd
from datetime import datetime
from typing import List, Dict
import logging

class DataTransformer:
    @staticmethod
    def clean_data(raw_data: List[Dict[str, str]]) -> pd.DataFrame:
        """
        Ham veri listesini alır, bir Pandas DataFrame'ine çevirir ve temizler.
        """
        if not raw_data:
            logging.warning("Temizlenecek veri bulunamadı.")
            return pd.DataFrame()

        # 1. Ham veriyi DataFrame e yükle
        df = pd.DataFrame(raw_data)

        # 2. Eksik/Boş  olan satırları at
        df.dropna(inplace=True)

        # 3. Fiyat  Sütununu Temizle 
       
        df['price'] = df['price'].astype(str)
        df['price'] = df['price'].str.replace('£', '', regex=False) # Sterlin işaretini sil
        df['price'] = df['price'].str.replace('Â', '', regex=False) # Encoding çöpünü sil
        
        # Temizlenen metni ondalıklı sayıya  çevir, hata çıkarsa 'NaN'  yap
        df['price'] = pd.to_numeric(df['price'], errors='coerce')
        df.dropna(subset=['price'], inplace=True) # Çevrilemeyen bozuk fiyatları at

        # 4. Stok Durumu (Availability) Sütununu Temizle (String -> Boolean)
        
        df['is_in_stock'] = df['availability'].apply(lambda x: True if 'In stock' in str(x) else False)
        
        # Artık 'availability' metin sütununa ihtiyacımız kalmadığı için siliyoruz
        df.drop(columns=['availability'], inplace=True)

        # 5. İşlem Zamanı (Execution Timestamp) Ekle
        
        df['execution_timestamp'] = datetime.now()

        return df

# Sadece bu dosyayı test etmek için
if __name__ == "__main__":
    
    sample_raw_data = [
        {'title': 'A Light in the Attic', 'price': 'Â£51.77', 'availability': 'In stock'},
        {'title': 'Tipping the Velvet', 'price': 'Â£53.74', 'availability': 'In stock (10 available)'},
        {'title': 'Dummy Out of Stock Book', 'price': 'Â£10.00', 'availability': 'Out of stock'}
    ]
    
    print("HAM VERİ:")
    print(sample_raw_data)
    print("\n" + "-"*40 + "\n")
    
    transformer = DataTransformer()
    cleaned_df = transformer.clean_data(sample_raw_data)
    
    print("TEMİZLENMİŞ VE DÖNÜŞTÜRÜLMÜŞ VERİ (DATAFRAME):")
    print(cleaned_df)
    
    print("\nVERİ TİPLERİ (SCHEMAS):")
    print(cleaned_df.dtypes)