import pandas as pd

df = pd.read_csv("../dados/compras.csv", parse_dates=["data"])

print(df.head())
print(df.info())