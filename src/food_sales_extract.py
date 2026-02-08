import pandas as pd
import numpy as np

class FoodSalesCleaner:
    def __init__(self, file_path):
        self.file_path = file_path

    #function for read and preprocessing
    def process_data(self, sheet_name):
        #create function read data
        df = pd.read_excel(self.file_path, sheet_name=sheet_name, header=None)

        
        def get_year(row):
            #get value when find year and create column for define data in year
            for val in row:
                s = str(val).strip()
                if s.isdigit() and len(s) == 4: return s
            return np.nan

        df['year_date'] = df.apply(get_year, axis=1)
        df['year_date'] = df['year_date'].ffill()

        #set header 
        header_row = df[df.astype(str).apply(lambda x: x.str.contains('ID')).any(axis=1)].iloc[0] #scan find ID and set to header
        df.columns = list(header_row[:-1]) + ['year_date'] # add column year_date

        #clean data
        df = df[df['ID'].astype(str) != 'ID']  # delete dup
        df = df[df['ID'].notna()]             
        df = df[~df['ID'].astype(str).str.contains(r'^\d{4}$')] #delete row at only show year (first row ex. 2022)

        #change data type 3column for calculate
        cols_to_fix = ['Qty', 'UnitPrice', 'TotalPrice']
        for col in cols_to_fix:
            df[col] = pd.to_numeric(df[col], errors='coerce').round(2)

        return df