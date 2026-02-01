import pandas as pd

df = pd.read_csv("../dados/compras.csv", parse_dates=["data"])
df["total"] = df["quantidade"] * df["preco_unitario"]

print("\nGasto por categoria:")
print(df.groupby("categoria")["total"].sum())

print("\nTop produtos:")
print(df.groupby("produto")["total"].sum().sort_values(ascending=False))

df["mes"] = df["data"].dt.month
print("\nGasto por mês:")
print(df.groupby("mes")["total"].sum())

df["ano"] = df["data"].dt.year
print("\nGasto por ano:")
print(df.groupby("ano")["total"].sum())
