import pandas as pd
import psycopg2

# Load CSV
df = pd.read_csv('../data/employee_data.csv')

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="hr_db",
    user="postgres",
    password="password"
)

cursor = conn.cursor()

# Insert data
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO employees VALUES (%s, %s, %s, %s, %s, %s)
    """, tuple(row))

conn.commit()
cursor.close()
conn.close()

print("Data loaded successfully!")