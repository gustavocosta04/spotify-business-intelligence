import pandas as pd
import random
from faker import Faker
from pathlib import Path

fake = Faker("pt_BR")

assinaturas = pd.read_csv("data/raw/assinaturas.csv")

canceladas = assinaturas[assinaturas["status"] == "Cancelada"].copy()

motivos = [
    "Preço",
    "Concorrência",
    "Pouco uso",
    "Problemas técnicos",
    "Outros"
]

pesos_motivos = [35, 25, 20, 12, 8]

cancelamentos = []

for i, assinatura in canceladas.iterrows():
    data_inicio = pd.to_datetime(assinatura["data_inicio"])

    data_cancelamento = fake.date_between(
        start_date=data_inicio,
        end_date="today"
    )

    cancelamentos.append({
        "cancelamento_id": len(cancelamentos) + 1,
        "usuario_id": assinatura["usuario_id"],
        "assinatura_id": assinatura["assinatura_id"],
        "plano": assinatura["plano"],
        "valor_mensal": assinatura["valor_mensal"],
        "motivo": random.choices(motivos, weights=pesos_motivos, k=1)[0],
        "data_cancelamento": data_cancelamento
    })

df = pd.DataFrame(cancelamentos)

caminho_saida = Path("data/raw/cancelamentos.csv")
caminho_saida.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(caminho_saida, index=False, encoding="utf-8-sig")

print(df.head())
print("\nArquivo gerado com sucesso!")
print(f"Total de cancelamentos: {len(df)}")
print("\nMotivos:")
print(df["motivo"].value_counts())