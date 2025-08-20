import pandas as pd
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv
load_dotenv()

def extract_dataset(csv_data) -> pd.DataFrame:
    return pd.read_csv(csv_data)


def load_into_db(dataset: pd.DataFrame, table_name:str):
    db_url = os.getenv('DB_URL') 
    if not db_url:
        raise ValueError("DB_URL is not set in .env")
    try:
        engine = create_engine(db_url)
        dataset.to_sql(table_name, engine, if_exists='replace', index=True)
    except Exception as e:
        print(f"Failed to load data into postgres database: {e}")

if __name__ == "__main__":
    data = extract_dataset("/data/Unicorn_Companies.csv") #Example dataset existing locally
    load_into_db(data, "unicorn_companies")
    #data\Amazon_Sale_Report.csv