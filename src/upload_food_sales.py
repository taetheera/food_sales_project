from sqlalchemy import create_engine
import pandas as pd

class PostgresLoader:
    #create function for connect to postgresql
    def __init__(self, user, password, host, port, db_name):
        self.connection_string = f"postgresql://{user}:{password}@{host}:{port}/{db_name}"
        self.engine = create_engine(self.connection_string)
    #create function for upload data to postgresql (option using replace... add new data and replace to old data)
    def load_data(self, df, table_name, if_exists='replace'):
        try:
            print(f"processing at: {table_name} uploading to postgresql")
            df.to_sql(
                name=table_name,
                con=self.engine, #connect
                if_exists=if_exists, #option (overwrite, append, replace ...)
                index=False, 
                method='multi' 
            )
            print(f"complete process and total record: {len(df)}")
        except Exception as e:
            print(f"ERROR! process please check: {e}")
            raise 