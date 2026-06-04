import pandas as pd
from faker import Faker
import random
from pathlib import Path

fake = Faker("pt_BR")

QUANTIDADE_USUARIOS = 10_000

cidades = [
    ("São Paulo", "SP"),
    ("Rio de Janeiro", "RJ"),
    ("Belo Horizonte", "MG"),
    ("Curitiba", "PR"),
    ("Porto Alegre", "RS"),
    ("Salvador", "BA"),
    ("Fortaleza", "CE"),
    ("Recife", "PE"),
    ("Brasília", "DF"),
    ("Campinas", "SP"),
    ("Goiânia", "GO"),
    ("Manaus", "AM"),
    ("Belém", "PA"),
    ("Florianópolis", "SC"),
    ("Vitória", "ES"),
]

planos = [
    "Free",
    "Premium Individual",
    "Universitário",
    "Premium Duo",
    "Premium Família",
]

pesos_planos = [
    60,  # Free
    25,  # Premium Individual
    8,   # Universitário
    5,   # Premium Duo
    2,   # Premium Família
]

usuarios = []

for i in range(QUANTIDADE_USUARIOS):
    cidade, estado = random.choice(cidades)

    usuarios.append({
        "usuario_id": i + 1,
        "nome": fake.name(),
        "idade": random.randint(16, 65),
        "cidade": cidade,
        "estado": estado,
        "plano": random.choices(planos, weights=pesos_planos, k=1)[0],
        "data_cadastro": fake.date_between(start_date="-3y", end_date="today"),
    })

df = pd.DataFrame(usuarios)

caminho_saida = Path("data/raw/usuarios.csv")
caminho_saida.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(caminho_saida, index=False, encoding="utf-8-sig")

print(df.head())
print("\nArquivo gerado com sucesso!")
print(f"Total de usuários: {len(df)}")
print(f"Caminho: {caminho_saida}")