import pandas as pd
from sqlalchemy import create_engine
from getpass import getpass

usuario = "postgres"

senha = getpass(
    "Digite sua senha do PostgreSQL: "
)

engine = create_engine(
    f"postgresql+psycopg2://{usuario}:{senha}@localhost:5432/spotify_bi"
)

print("Lendo CSV...")

streams = pd.read_csv(
    "data/raw/streams.csv"
)

print(
    f"Total de registros encontrados: {len(streams)}"
)

print("Enviando para PostgreSQL...")

streams.to_sql(
    "streams",
    engine,
    if_exists="append",
    index=False,
    chunksize=5000,
    method="multi"
)

print("\n✅ Upload concluído com sucesso!")