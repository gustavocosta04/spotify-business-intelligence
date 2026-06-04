import pandas as pd
import random
from faker import Faker
from pathlib import Path

fake = Faker("pt_BR")

usuarios = pd.read_csv("data/raw/usuarios.csv")

generos = [
    "Sertanejo",
    "Pagode",
    "Funk",
    "Trap/Rap",
    "Pop BR",
    "MPB",
    "Eletrônica"
]

pesos_generos = [35, 22, 18, 10, 8, 4, 3]

artistas_por_genero = {
    "Sertanejo": [
        "Henrique & Juliano",
        "Jorge & Mateus",
        "Gusttavo Lima",
        "Ana Castela",
        "Zé Neto & Cristiano",
        "Matheus & Kauan",
        "Luan Santana"
    ],
    "Pagode": [
        "Menos é Mais",
        "Sorriso Maroto",
        "Dilsinho",
        "Ferrugem",
        "Péricles",
        "Thiaguinho",
        "Grupo Revelação"
    ],
    "Funk": [
        "MC Ryan SP",
        "MC IG",
        "MC Daniel",
        "MC Hariel",
        "MC Cabelinho",
        "Anitta",
        "Kevin O Chris"
    ],
    "Trap/Rap": [
        "Matuê",
        "Teto",
        "WIU",
        "Veigh",
        "Filipe Ret",
        "Orochi",
        "Djonga"
    ],
    "Pop BR": [
        "Anitta",
        "Ludmilla",
        "Luísa Sonza",
        "Jão",
        "Iza",
        "Gloria Groove",
        "Pabllo Vittar"
    ],
    "MPB": [
        "Caetano Veloso",
        "Gilberto Gil",
        "Maria Bethânia",
        "Djavan",
        "Marisa Monte",
        "Chico Buarque",
        "Elis Regina"
    ],
    "Eletrônica": [
        "Alok",
        "Vintage Culture",
        "KVSH",
        "Dubdogz",
        "Cat Dealers",
        "Illusionize",
        "Liu"
    ]
}

musicas_por_genero = {
    "Sertanejo": [
        "Erro Gostoso",
        "A Maior Saudade",
        "Propaganda",
        "Haverá Sinais",
        "Seu Brilho Acabou",
        "Pactos",
        "Arranhão"
    ],
    "Pagode": [
        "Coração Partido",
        "Lapada Dela",
        "Péssimo Negócio",
        "Me Bloqueia",
        "Até Que Durou",
        "Falta Você",
        "Deixa Acontecer"
    ],
    "Funk": [
        "Tubarão Te Amo",
        "Set dos Casados",
        "Faz um Vuk Vuk",
        "Dentro da Hilux",
        "Tá OK",
        "Envolver",
        "Evoque Prata"
    ],
    "Trap/Rap": [
        "Conexões de Máfia",
        "Vampiro",
        "Fim de Semana no Rio",
        "Máquina do Tempo",
        "Novo Balanço",
        "Me Sinto Abençoado",
        "Poesia Acústica"
    ],
    "Pop BR": [
        "Maldivas",
        "A Danada Sou Eu",
        "Idiota",
        "Modo Turbo",
        "Dona de Mim",
        "Penhasco",
        "Amor de Que"
    ],
    "MPB": [
        "Sozinho",
        "Aquele Abraço",
        "O Leãozinho",
        "Flor de Lis",
        "Ainda Bem",
        "Construção",
        "Como Nossos Pais"
    ],
    "Eletrônica": [
        "Hear Me Now",
        "In The Dark",
        "Deep Inside",
        "Fuego",
        "Make U Sweat",
        "Save Me",
        "Free My Mind"
    ]
}

QUANTIDADE_STREAMS = 100_000

streams = []

for i in range(QUANTIDADE_STREAMS):
    usuario = usuarios.sample(1).iloc[0]

    genero = random.choices(
        generos,
        weights=pesos_generos,
        k=1
    )[0]

    artista = random.choice(artistas_por_genero[genero])
    musica = random.choice(musicas_por_genero[genero])

    streams.append({
        "stream_id": i + 1,
        "usuario_id": int(usuario["usuario_id"]),
        "artista": artista,
        "musica": musica,
        "genero": genero,
        "tempo_escutado_segundos": random.randint(30, 300),
        "data_stream": fake.date_time_between(start_date="-1y", end_date="now")
    })

df = pd.DataFrame(streams)

caminho_saida = Path("data/raw/streams.csv")
caminho_saida.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(caminho_saida, index=False, encoding="utf-8-sig")

print(df.head())
print("\nArquivo gerado com sucesso!")
print(f"Total de streams: {len(df)}")

print("\nTop gêneros:")
print(df["genero"].value_counts())

print("\nTop artistas:")
print(df["artista"].value_counts().head(10))