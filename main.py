import logging
from scripts.extract import extract_data
from scripts.transform import transform_data
from scripts.load import load_data

logging.basicConfig(
    filename = ('output/etl_log'),
    level = logging.INFO,
    format = '%(asctime)s - %(levelname)s - %(message)s'
)


def validate_data(data):

    if data.empty:
        logging.info("Dataset is empty!")
        raise ValueError("Dataset is empty")
    
    logging.info(f'Total rows extracted: {len(data)}')
    
    missing_values = data.isnull().sum()

    logging.info(f'Missing values before cleaning:\n{missing_values}')

def main():
    file_path = "data/titanic.csv"
    db_path = "output/titanic.db"

    # Extract data
    data = extract_data(file_path)

    # Validate data
    validate_data(data)

    # Transform data
    transformed_data = transform_data(data)

    # Load data
    load_data(transformed_data,db_path)



if __name__ == "__main__":
    main()