# Food Sales ETL Pipeline

## Project Structure
```text
food_sales_etl/
├── config.yaml          # ไฟล์กำหนดค่าตัวแปรต่างๆ
├── cleaner.py           # Logic สำหรับการ Clean และ Transform ข้อมูล (Class-based)
├── main.py              # ไฟล์หลักสำหรับสั่งรัน Pipeline
├── requirements.txt     # รายการ Libraries ที่ต้องติดตั้ง
└── README.md            # คู่มือการใช้งานโปรเจกต์

วิธีการใช้
1.Prerequisites
ติดตั้ง Python 3.x
มีฐานข้อมูล PostgreSQL และสร้าง Database ชื่อ challenge
ติดตั้ง Libraries ที่จำเป็น:
Bash: pip install -r requirements.txt

2.Configuration
แก้ไขไฟล์ config.yaml ให้ตรงกับสภาพแวดล้อม:
ระบุ user, pass, host ของ PostgreSQL
ระบุ Path ของไฟล์ Excel ต้นทาง

3.Running the Pipeline
สั่งรันโปรเจกต์ผ่าน Terminal:
Bash: python main.py

## Orchestration & Scheduling
```text
using Crontab
1.Open Terminal 
Bash: crontab -e

2.click i and add schedule
Bash: 0 8 * * /Users/home/Desktop/Food_sales/.venv/bin/python /Users/home/Desktop/Food_sales/src/main.py

3.click ESC and click :wq and then click Enter finish

4.check schedule (open teminal)
Bash: crontab -l

5.check log (open teminal)
Bash: log show --predicate 'process == "cron"' --last 5m
```

!<img width="345" height="511" alt="image" src="https://github.com/user-attachments/assets/f38e8a05-c993-494d-a08d-5c69c466dd9b" />



