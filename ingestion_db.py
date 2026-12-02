import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

logging.basicConfig(
    filename='Logs/ingestion_db.log',
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

engine = create_engine('sqlite:///inventory.db')

def ingest_db(df, table_name,engine):
    '''This function will ingest the dataframe into the database table'''
    df.to_sql(table_name, con=engine, if_exists='replace',index=False)


def load_raw_data():
    '''This function will load the CSVs as dataframe & will ingest it into a db file'''
    start = time.time()
    for file in os.listdir('Data'):
        df = pd.read_csv('Data/'+file)
        logging.info(f"Ingesting {file} in db")
        ingest_db(df,file[:-4],engine)
    end = time.time()

    time_taken = (end - start) / 60
    logging.info("-----------------------------Ingestion Complete-----------------------------")
    logging.info(f"Total Time taken: {time_taken} minutes")



if __name__ == '__main__':
    load_raw_data()