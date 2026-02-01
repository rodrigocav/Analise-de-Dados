import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../dados/compras.csv", parse_dates=["data"])
df["total"] = df["quantidade"] * df["preco_unitario"]

# 1º gráfico
gastos_categoria = df.groupby("categoria")["total"].sum()
gastos_categoria.plot(kind="bar", title="Gasto por Categoria")
plt.show()

# 2º gráfico: gasto por mês
df["mes"] = df["data"].dt.month
gastos_mes = df.groupby("mes")["total"].sum()

# 3º gráfico: gasto por mês
df["ano"] = df["data"].dt.year
gastos_ano = df.groupby("ano")["total"].sum()

gastos_ano.plot(kind="bar", title="Gasto por Ano")
plt.xlabel("Ano")
plt.ylabel("Total")
plt.show()


gastos_mes.plot(kind="line", title="Gasto por Mês", marker="o")
plt.show()
