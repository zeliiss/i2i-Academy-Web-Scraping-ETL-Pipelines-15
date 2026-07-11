import requests
from bs4 import BeautifulSoup
from typing import List, Dict
import logging

class WebScraper:
    def __init__(self, base_url: str):
        # Hedef siteyi başlatırken alıyoruz ki sınıf farklı siteler için de esnek olsun
        self.base_url = base_url

    def extract_books(self) -> List[Dict[str, str]]:
        """
        Belirtilen URL'den kitap adı, fiyatı ve stok durumunu çeker.
        """
        try:
            # Siteye HTTP GET isteği atıyoruz
            response = requests.get(self.base_url, timeout=10)
            
            # Eğer site 200 (Başarılı) dışında bir kod dönerse hata fırlatır
            response.raise_for_status()
        except requests.RequestException as e:
            logging.error(f"Web sitesine bağlanırken hata oluştu: {e}")
            return [] # Hata durumunda boş liste dönüyoruz ki sistem çökmesin

        # Gelen HTML metnini BeautifulSoup ile ayrıştırılabilir hale getiriyoruz
        soup = BeautifulSoup(response.text, 'html.parser')
        books_data = []

        # Sitedeki her bir kitap 'product_pod' sınıfına sahip bir <article> etiketindedir
        articles = soup.find_all('article', class_='product_pod')

        for article in articles:
            # 1. Kitap Adını (Title) Bulma
            # Başlık, <h3> etiketinin içindeki <a> etiketinin 'title' özelliğinde (attribute) duruyor
            title_element = article.find('h3').find('a')
            title = title_element['title'] if title_element else None

            # 2. Fiyatı Bulma
            # Fiyat, 'price_color' sınıfına sahip <p> etiketinin içinde yazıyor
            price_element = article.find('p', class_='price_color')
            price = price_element.text if price_element else None

            # 3. Stok Durumunu (Availability) Bulma
            # Stok durumu 'instock availability' sınıfına sahip <p> etiketinde
            stock_element = article.find('p', class_='instock availability')
            availability = stock_element.text.strip() if stock_element else None

            # Sadece üç veri de eksiksiz bulunabildiyse listeye ekliyoruz
            if title and price and availability:
                books_data.append({
                    "title": title,
                    "price": price,
                    "availability": availability
                })

        return books_data

# Eğer sadece bu dosyayı test etmek istersen aşağıdaki blok çalışır.
# Başka dosyadan çağrıldığında buralar çalışmaz.
if __name__ == "__main__":
    TARGET_URL = "http://books.toscrape.com/"
    scraper = WebScraper(TARGET_URL)
    data = scraper.extract_books()
    
    print(f"Toplam {len(data)} kitap başarıyla çekildi.")
    if data:
        print("Örnek ilk kayıt:", data[0])