
import mysql.connector
import pandas as pd

# 1. Database Connection
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="manikanta@556",
    database="sales_db"
)

cursor = con.cursor()

# 2. Insert Data
query = """
INSERT INTO sales
(order_id, customer_name, product, quantity, price, order_date)
VALUES (%s, %s, %s, %s, %s, %s)
"""

data = [
    (101, "Mani", "Laptop", 2, 50000, "2026-01-10"),
    (102, "Ravi", "Mobile", 1, 20000, "2026-01-11"),
    (103, None, "Laptop", 1, 50000, "2026-01-12"),
    (104, "Kiran", "Headphones", 3, 2000, "2026-01-13"),
    (102, "Ravi", "Mobile", 1, 20000, "2026-01-11"),
    (105, "Arun", "Keyboard", 0, 1500, "2026-01-14"),
    (106, "Sita", "Mouse", 2, None, "2026-01-15")
]

cursor.executemany(query, data)
con.commit()

# 3. Fetch Data
cursor.execute("SELECT * FROM sales")

rows = cursor.fetchall()

columns = [col[0] for col in cursor.description]

# 4. Convert into Pandas DataFrame
df = pd.DataFrame(rows, columns=columns)

print("Original Dataset:")
print(df)

# 5. Data Cleaning

# Remove duplicate records
df.drop_duplicates(subset="order_id", inplace=True)

# Fill missing customer names
df["customer_name"] = df["customer_name"].fillna("Unknown")

# Remove rows with missing values
df.dropna(inplace=True)

# Remove invalid quantities
df = df[df["quantity"] > 0]

# Convert date column
df["order_date"] = pd.to_datetime(df["order_date"])

# 6. Display Cleaned Data
print("\nCleaned Dataset:")
print(df)

# 7. Export into Excel
df.to_excel("Sales_Data.xlsx", index=False)

print("\nCleaned data successfully stored in Excel!")

# 8. Close Connection
cursor.close()
con.close()
