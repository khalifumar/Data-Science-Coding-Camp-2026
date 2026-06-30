import time
import logging
from main import run_pipeline

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def realtime_job():
    logging.info("Memulai")
    run_pipeline()
    logging.info("Selesai")

if __name__ == "__main__":
    logging.info("Memulai")
    
    realtime_job()
    
    import time
    while True:

        time.sleep(3600)
        realtime_job()
