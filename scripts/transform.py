import logging

def transform_data(data):
    
    logging.info("Starting data transformation")

    # Checked for required columns 
    required_columns = ['Age', 'Fare', 'SibSp']

    for col in required_columns:
        if col not in data.columns:
            logging.info(f'Missing required columns before cleaning: {col}')
            raise ValueError(f'Missing required columns before cleaning: {col}')

    # Removing rows where Age is missing
    data_cleaned = data.dropna(subset=["Age"]).copy()

    # Create new column
    data_cleaned['Fare per person'] = data_cleaned['Fare'] / data_cleaned['SibSp'] + 1

    logging.info("Data transformtion completed successfully!")
    logging.info(f'Rows after cleaning: {len(data_cleaned)}')

    return data_cleaned