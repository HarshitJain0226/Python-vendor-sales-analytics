import pandas as pd 
import os
from sqlalchemy import create_engine
from urllib.parse import quote_plus
import logging
import time
from sqlalchemy.exc import SQLAlchemyError
logging.basicConfig(
    filename= r"C:\Users\HP\Documents\Projects\Data Analytics\Vendor_inventyory\logs\ingestion_db.log",
    level = logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode= "a",
    encoding="utf-8"
)

password = quote_plus("Moksha@24_jain")  # URL-encode special chars in password
engine = create_engine(f'mysql+mysqlconnector://root:{password}@localhost/inventory')

def ingest_db(df, table_name, engine):
    try:
        with engine.begin() as conn:
            df.to_sql(
                name=table_name,
                con=conn,
                if_exists='replace',
                index=False,
                chunksize=10000  # Break large inserts into chunks
            )
        logging.info(f"[SUCCESS] Ingested '{table_name}' into database.")
    except SQLAlchemyError as e:
        print(f"[ERROR] Ingesting '{table_name}':", e)


def load_raw_data():
    start = time.time()
    DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')

    for file in os.listdir(DATA_DIR):
        if file.endswith('.csv'):
            file_path = os.path.join(DATA_DIR, file)
            table_name = file[:-4]  

            try:
                try:
                    df = pd.read_csv(file_path,encoding="utf-8")
                    encoding_used = "utf-8"
                except UnicodeDecodeError:
                    print(f'[WARN] Retrying {file} with latin1 encoding...')
                    encoding_used = 'latin1'

                df.columns = df.columns.str.strip()  # Clean column names
                print(f"Processing {file} → Shape: {df.shape}")
                ingest_db(df, table_name, engine)
            except pd.errors.ParserError as e:
                print(f"[ERROR] Parsing '{file}':", e)
            except FileNotFoundError as e:
                print(f"[ERROR] File not found '{file}':{e}")
                logging.error(f"File not found: {file}")
            except Exception as e:
                print(f"[ERROR] Reading/Ingesting '{file}':", e)
                logging.error(f"Error reading {file}: {e}")


    end = time.time()
    total_time = (end - start)/60
    logging.info('---------------Ingestion complete---------------')
    logging.info(f'Total Time Taken: {total_time:.2f} minutes')

if __name__ == '__main__':
    load_raw_data()