import pandas as pd
import logging
import os
from sqlalchemy import create_engine
from googleapiclient.discovery import build
from google.oauth2 import service_account

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def save_to_csv(df: pd.DataFrame, path: str = 'fashion_products.csv'):
    try:
        df.to_csv(path, index=False)
        logging.info(f"Data berhasil disimpan ke CSV: {path}")
    except Exception as e:
        logging.error(f"Error saat menyimpan ke CSV: {e}")

def save_to_postgres(df: pd.DataFrame, string_koneksi: str, nama_tabel: str = 'fashion_data'):
    try:
        engine = create_engine(string_koneksi)
        df.to_sql(nama_tabel, engine, if_exists='replace', index=False)
        logging.info(f"Data berhasil disimpan ke PostgreSQL table: {nama_tabel}")
    except Exception as e:
        logging.error(f"Error saat menyimpan ke PostgreSQL: {e}")

def save_to_gsheets(df: pd.DataFrame, file_kredensial: str, spreadsheet_id: str, range_name: str = 'Sheet1!A1'):
    try:
        if not os.path.exists(file_kredensial):
            logging.warning(f"Google sheets credentials file '{file_kredensial}' tidak ditemukan")
            return

        scopes = ['https://www.googleapis.com/auth/spreadsheets']
        creds = service_account.Credentials.from_service_account_file(file_kredensial, scopes=scopes)
        service = build('sheets', 'v4', credentials=creds)
        
        df_str = df.astype(str)
        df_str.replace('nan', '', inplace=True)
        values = [df_str.columns.tolist()] + df_str.values.tolist()
        body = {'values': values}
        
        result = service.spreadsheets().values().update(
            spreadsheetId=spreadsheet_id, range=range_name,
            valueInputOption='USER_ENTERED', body=body
        ).execute()
        
        logging.info(f"{result.get('updatedCells')} cells updated in Google Sheets.")
    except Exception as e:
        logging.error(f"Error saat menyimpan ke Google Sheets: {e}")
