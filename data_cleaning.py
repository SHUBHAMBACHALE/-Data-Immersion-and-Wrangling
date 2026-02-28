import pandas as pd
from datetime import datetime

df = pd.read_csv("sales_raw_data.csv")

print("Initial Data Shape:", df.shape)
df = df.drop_duplicates()

df['date_of_birth'] = pd.to_datetime(df['date_of_birth'], errors='coerce')

median_year = int(df['date_of_birth'].dt.year.median())
df['date_of_birth'].fillna(pd.Timestamp(f"{median_year}-01-01"), inplace=True)

df['order_date'] = pd.to_datetime(df['order_date'])

df['gender'] = df['gender'].str.upper()
df['city'] = df['city'].str.title()

current_year = datetime.now().year
df['customer_age'] = current_year - df['date_of_birth'].dt.year

df.to_csv("sales_cleaned_data.csv", index=False)

print("Cleaning Completed.")
print("Final Data Shape:", df.shape)