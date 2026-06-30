import pandas as pd
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    try:
        if df.empty:
            logging.warning("Dataframe kosong, tidak ada yang ditransformasi")
            return df

        df['timestamp'] = datetime.now().isoformat()

        df = df[df['Title'] != 'Unknown Product'].copy()
        df = df[df['Price'] != 'Price Unavailable']
        df = df[df['Rating'] != 'Rating: ⭐ Invalid Rating / 5']
        df = df[df['Rating'] != 'Rating: Not Rated']

        df = df.drop_duplicates()
        df = df.dropna()

        df['Price'] = df['Price'].str.replace('$', '', regex=False).str.strip()
        df['Price'] = pd.to_numeric(df['Price'], errors='coerce') * 16000
        
        df['Rating'] = df['Rating'].str.extract(r'⭐\s*([\d\.]+)', expand=False)
        df['Rating'] = df['Rating'].astype(float)

        df['Colors'] = df['Colors'].str.extract(r'(\d+)', expand=False)
        df['Colors'] = pd.to_numeric(df['Colors'], errors='coerce')
        df = df.dropna(subset=['Colors'])
        df['Colors'] = df['Colors'].astype('int64')

        df['Size'] = df['Size'].str.replace(r'^Size:\s*', '', regex=True).str.strip()
        df['Size'] = df['Size'].astype("string")

        df['Gender'] = df['Gender'].str.replace(r'^Gender:\s*', '', regex=True).str.strip()
        df['Gender'] = df['Gender'].astype("string")

        df = df.dropna()

        logging.info("Transformasi data berhasil.")
        return df

    except Exception as e:
        logging.error(f"Error saat transformasi data: {e}")
        return pd.DataFrame()
