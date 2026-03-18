import pandas as pd
import logging

def extract_data(file_path):
    
    logging.info("Starting with ETL pipeline....")
    logging.info("Extracting data from CSV File")

    data = pd.read_csv(file_path)

    logging.info("Data extracted successfully!")

    return data