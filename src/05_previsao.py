import pandas as pd

df = pd.read_csv("../dados/compras.csv", parse_dates=["data"])
df["total"] = df["quantidade"] * df["preco_unitario"]

media_mensal = df.groupby(df["data"].dt.month)["total"].mean()
print("Previsão de gasto médio mensal:")
print(media_mensal)
