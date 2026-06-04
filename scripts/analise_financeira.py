import pandas as pd

df = pd.read_csv("data/raw/assinaturas.csv")

# Apenas assinaturas ativas
ativas = df[df["status"] == "Ativa"]

mrr = ativas["valor_mensal"].sum()

usuarios_pagantes = ativas[ativas["valor_mensal"] > 0].shape[0]

ticket_medio = (
    ativas[ativas["valor_mensal"] > 0]["valor_mensal"].mean()
)

print("\n===== KPI FINANCEIROS =====")

print(f"MRR: R$ {mrr:,.2f}")

print(f"Usuários Pagantes: {usuarios_pagantes}")

print(f"Ticket Médio: R$ {ticket_medio:.2f}")

print("\n===== RECEITA POR PLANO =====")

print(
    ativas.groupby("plano")["valor_mensal"]
    .sum()
    .sort_values(ascending=False)
)