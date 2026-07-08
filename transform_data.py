import pandas as pd
from sqlalchemy import create_engine

# 1. Connection setup
connection_string = "mssql+pyodbc://localhost\\SQLEXPRESS/ECommerceDB?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
engine = create_engine(connection_string)

# 2. SQL se data read karna
df = pd.read_sql("SELECT * FROM Orders", engine)

# 3. Evaluation/Analysis
print("--- Data Evaluation Summary ---")
total_revenue = df['TotalAmount'].sum()
completed_orders = df[df['Status'] == 'Completed'].shape[0]

print(f"Total Revenue: {total_revenue:.2f}")
print(f"Total Completed Orders: {completed_orders}")
print(df.describe()) # Ye aapke data ka pura mathematical evaluation de dega