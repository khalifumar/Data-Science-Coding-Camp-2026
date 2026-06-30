import requests
from bs4 import BeautifulSoup
import pandas as pd
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def extract_data(base_url="https://fashion-studio.dicoding.dev"):
    all_data = []
    url_sekarang = base_url
    
    try:
        while url_sekarang:
            logging.info(f"Mengekstrak data dari: {url_sekarang}")
            response = requests.get(url_sekarang)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            cards = soup.find_all('div', class_='collection-card')
            
            for card in cards:
                judul_elemen = card.find('h3', class_='product-title')
                judul = judul_elemen.text.strip() if judul_elemen else None
                
                wadah_harga = card.find('div', class_='price-container')
                harga = wadah_harga.text.strip() if wadah_harga else None
                
                detail = card.find('div', class_='product-details')
                rating, warna, ukuran, gender = None, None, None, None
                
                if detail:
                    paragraf = detail.find_all('p')
                    for p in paragraf:
                        teks = p.text.strip()
                        if teks.startswith('Rating'):
                            rating = teks
                        elif 'Color' in teks:
                            warna = teks
                        elif teks.startswith('Size'):
                            ukuran = teks
                        elif teks.startswith('Gender'):
                            gender = teks
                
                all_data.append({
                    'Title': judul,
                    'Price': harga,
                    'Rating': rating,
                    'Colors': warna,
                    'Size': ukuran,
                    'Gender': gender
                })
                
            link_selanjutnya = None
            paginasi = soup.find('ul', class_='pager pagination')
            if paginasi:
                item_selanjutnya = paginasi.find('li', class_='page-item next')
                if item_selanjutnya and not 'disabled' in item_selanjutnya.get('class', []):
                    a_tag = item_selanjutnya.find('a')
                    if a_tag and a_tag.get('href'):
                        url_selanjutnya = a_tag.get('href')
                        if not url_selanjutnya.startswith('http'):
                            url_selanjutnya = base_url.rstrip('/') + '/' + url_selanjutnya.lstrip('/')
                        link_selanjutnya = url_selanjutnya
            
            url_sekarang = link_selanjutnya
            
        logging.info(f"Berhasil mendapatkan {len(all_data)} data.")
        return pd.DataFrame(all_data)
        
    except requests.exceptions.RequestException as e:
        logging.error(f"Error jaringan saat ekstraksi: {e}")
        return pd.DataFrame()
    except Exception as e:
        logging.error(f"Error tak terduga saat ekstraksi: {e}")
        return pd.DataFrame()

if __name__ == '__main__':
    df = extract_data()
    print(df.head())
