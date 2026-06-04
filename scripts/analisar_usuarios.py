import pandas as pd

df = pd.read_csv("data/raw/usuarios.csv")

print("\n===== INFORMAÇÕES =====")
print(df.info())

print("\n===== PRIMEIRAS LINHAS =====")
print(df.head())

print("\n===== DISTRIBUIÇÃO DOS PLANOS =====")
print(df["plano"].value_counts())

print("\n===== IDADE MÉDIA =====")
print(round(df["idade"].mean(), 2))