import pandas as pd
import os
from sqlalchemy import create_engine
import time
import logging

logging.basicConfig(
    filename='logs/ingestion_db.log',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filemode='a'
)

engine = create_engine('sqlite:///inventory.db')

def ingest_db(df, table_name, engine):
    '''this function ingests a dataframe into a database table. If the table already exists, it will be replaced.'''
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)

def load_raw_data():    
    '''ths function loads all csv files in the data folder into the database.'''
    start = time.time()
    for file in os.listdir('data'):
        if '.csv' in file:
            df = pd.read_csv('data\\'+file)
            logging.info(f"Ingesting {file} into database.")
            print(df.shape)
            ingest_db(df, file[:-4], engine)
    logging.info("----------Data ingestion completed---------.")
    end = time.time()
    logging.info(f"Data ingestion completed in {(end - start)/60} minutes.")

if __name__ == "__main__":
    load_raw_data()