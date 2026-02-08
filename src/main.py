import yaml
from food_sales_extract import FoodSalesCleaner
from upload_food_sales import PostgresLoader
#set pipeline
def run_pipeline():
    #load config
    with open("config/config.yaml", "r") as f:
        cfg = yaml.safe_load(f)

    cleaner = FoodSalesCleaner(cfg['file_paths']['input_excel'])
    df_cleaned = cleaner.process_data(cfg['file_paths']['sheet_name'])

    db_cfg = cfg['database']
    loader = PostgresLoader(
        user=db_cfg['user'],
        password=db_cfg['pass'],
        host=db_cfg['host'],
        port=db_cfg['port'],
        db_name=db_cfg['name']
    )
    
    loader.load_data(df_cleaned, table_name='food_sales')

if __name__ == "__main__":
    run_pipeline()
