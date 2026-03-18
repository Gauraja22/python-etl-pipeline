import sqlite3
import logging

def load_data(data,db_path):
    
    logging.info("Loading data into SQLite database")

    conn = sqlite3.connect('output/titanic_db')

    data.to_sql("titanic_cleaned",conn,if_exists='replace',index=False)

    # Review the data
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM titanic_cleaned")
    rows = cursor.fetchone()
    logging.info(f'Totals rows loaded in database: {rows[0]}')

    # Another analysis
    cursor.execute('''SELECT SURVIVED,count(*)
                FROM titanic_cleaned   
                GROUP BY SURVIVED''')
    
    result = cursor.fetchall()
    logging.info(f'Survival count: {result}')

    conn.close()

    logging.info("Data loaded successfully!")