import logging
import os
from utils.extract import extract_data
from utils.transform import transform_data
from utils.load import save_to_csv, save_to_postgres, save_to_gsheets

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def run_pipeline():
    logging.info("Extraction")
    URL = "https://fashion-studio.dicoding.dev"
    data_mentah = extract_data(URL)
    
    if data_mentah.empty:
        logging.error("Gagal")
        return

    logging.info("Transformation")
    data_bersih = transform_data(data_mentah)
    
    if data_bersih.empty:
        logging.error("Gagal")
        return
    
    logging.info(f"Jumlah data: {len(data_bersih)}")
    logging.info("Load")
    
    save_to_csv(data_bersih, path='products.csv')

    koneksi_db = os.environ.get('POSTGRES_CONN', 'postgresql://postgres:Harussukses230205@localhost:5432/codingCamp2026')
    if koneksi_db and 'user:password' not in koneksi_db:
        save_to_postgres(data_bersih, koneksi_db)
    else:
        logging.info("Tidak ada koneksi ke PostgreSQL")

    kredensial_gsheets = os.environ.get('GOOGLE_SHEETS_CREDENTIALS', 'google-sheets-api.json')
    id_gsheets = os.environ.get('GOOGLE_SHEETS_ID', '1OdGrIqjw8EmcvDotYi9Ykjj1K9IglyxLwoIayTPH1Gs')
    if id_gsheets != 'your_spreadsheet_id':
        save_to_gsheets(data_bersih, kredensial_gsheets, id_gsheets)
        # Spreadsheet bisa diakses di https://docs.google.com/spreadsheets/d/1OdGrIqjw8EmcvDotYi9Ykjj1K9IglyxLwoIayTPH1Gs/edit?usp=sharing

    else:
        logging.info("Tidak ada koneksi ke Google Sheets")

    logging.info("Selesai")

if __name__ == '__main__':
    run_pipeline()
