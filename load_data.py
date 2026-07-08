import pandas as pd
from sqlalchemy import create_engine

# 1. CSV file load karna
df = pd.read_csv('data/orders.csv')

# 2. SQL Server connection string (Apne Server name se 'YOUR_SERVER_NAME' replace karein)
connection_string = "mssql+pyodbc://DESKTOP-18DFCFE\\SQLEXPRESS/ECommerceDB?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
engine = create_engine(connection_string)

# # 3. Data ko SQL table mein load karna
# 'append' ki jagah 'replace' use karein taaki table har baar refresh ho jaye
df.to_sql("Orders", con=engine, if_exists="replace", index=False)

print("Data successfully SQL Server mein load ho gaya!")