import pandas as pd
import random
from datetime import datetime, timedelta

# Dummy data generate karna
data = []
for i in range(1, 11):
    data.append({
        "OrderID": 1000 + i,
        "CustomerID": random.randint(100, 500),
        "OrderDate": (datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d'),
        "TotalAmount": round(random.uniform(50.0, 500.0), 2),
        "Status": random.choice(['Completed', 'Pending', 'Cancelled'])
    })

df = pd.DataFrame(data)
df.to_csv("orders.csv", index=False)
print("orders.csv file successfully ban gayi hai!")