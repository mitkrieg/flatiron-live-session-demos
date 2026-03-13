import pandas as pd

df = pd.read_csv('../chocolate_sales_2025_dataset.csv')

print(df.Product_Type.value_counts())