import pandas as pd
from sqlalchemy import create_engine

usuario = "postgres"
senha = "gugubiel72"

engine = create_engine(
    f"postgresql+psycopg2://{usuario}:{senha}@localhost:5432/spotify_bi"
)

cancelamentos = pd.read_csv(
    "data/raw/cancelamentos.csv"
)

cancelamentos.to_sql(
    "cancelamentos",
    engine,
    if_exists="append",
    index=False
)

print("Cancelamentos importados com sucesso!")