import yaml
from food_sales_extract import FoodSalesCleaner

def dry_run_test():
    with open("config/config.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    cleaner = FoodSalesCleaner(cfg['file_paths']['input_excel'])
    df_cleaned = cleaner.process_data(cfg['file_paths']['sheet_name'])

    print("=== ตรวจสอบผลลัพธ์การ Clean ข้อมูล ===")

    print("\n[5 แถวแรก]:")
    print(df_cleaned.head())
    
    print("\n[5 แถวสุดท้าย]:")
    print(df_cleaned.tail())

    print("\n[จำนวนรายการแยกตามปี]:")
    print(df_cleaned.groupby('year_date').size())

    print("\n[ยอดรวมรายได้แยกตามปี (Total Price by Year)]:")

    yearly_sales = df_cleaned.groupby('year_date')['TotalPrice'].sum()
    print(yearly_sales)

    print("\n[สรุปรายงานการขายรายปี]:")
    for year, total in yearly_sales.items():
        print(f"ปี {year} | ยอดขายรวม: {total:,.2f}")

    print("\n[ตรวจสอบ Data Types]:")
    print(df_cleaned.dtypes)

if __name__ == "__main__":
    dry_run_test()