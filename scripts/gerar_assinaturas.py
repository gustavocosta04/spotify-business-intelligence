import pandas as pd
import random
from faker import Faker
from pathlib import Path

fake = Faker("pt_BR")

# Ler usuários já gerados
usuarios = pd.read_csv("data/raw/usuarios.csv")

# Valores dos planos
valores_planos = {
    "Free": 0.00,
    "Universitário": 11.90,
    "Premium Individual": 21.90,
    "Premium Duo": 27.90,
    "Premium Família": 34.90
}

assinaturas = []

for _, usuario in usuarios.iterrows():

    status = random.choices(
        ["Ativa", "Cancelada"],
        weights=[85, 15],
        k=1
    )[0]

    assinaturas.append({
        "assinatura_id": len(assinaturas) + 1,
        "usuario_id": usuario["usuario_id"],
        "plano": usuario["plano"],
        "valor_mensal": valores_planos[usuario["plano"]],
        "status": status,
        "data_inicio": fake.date_between(
            start_date="-3y",
            end_date="today"
        )
    })

df = pd.DataFrame(assinaturas)

caminho_saida = Path("data/raw/assinaturas.csv")
caminho_saida.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(caminho_saida, index=False, encoding="utf-8-sig")

print(df.head())

print("\nArquivo gerado com sucesso!")
print(f"Total de assinaturas: {len(df)}")

print("\nDistribuição dos Status:")
print(df["status"].value_counts())