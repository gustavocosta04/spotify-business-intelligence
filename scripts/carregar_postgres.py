import pandas as pd
from sqlalchemy import create_engine
from getpass import getpass

usuario = "postgres"
senha = getpass("Digite a senha do PostgreSQL: ")
host = "localhost"
porta = "5432"
banco = "spotify_bi"

engine = create_engine(
    f"postgresql+psycopg2://{usuario}:{senha}@{host}:{porta}/{banco}"
)

usuarios = pd.read_csv("data/raw/usuarios.csv")
assinaturas = pd.read_csv("data/raw/assinaturas.csv")

usuarios.to_sql(
    "usuarios",
    engine,
    if_exists="append",
    index=False
)

assinaturas.to_sql(
    "assinaturas",
    engine,
    if_exists="append",
    index=False
)

print("Dados importados com sucesso!")