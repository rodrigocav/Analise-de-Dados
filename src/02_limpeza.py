import pandas as pd

df = pd.read_csv("../dados/compras.csv")

df.dropna(inplace=True)
df["preco_unitario"] = df["preco_unitario"].astype(float)

print("Dados limpos com sucesso")