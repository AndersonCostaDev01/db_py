# database.py
from sqlalchemy import create_engine # importa o modulo de criação do sqlalchemy
from sqlalchemy.orm import sessionmaker, declarative_base # importa os modulos de sessão e base declarativa do sqlalchemy

DATABASE_URL = 'sqlite:///crud.db' # Define o banco que sera usado na aplicação

engine = create_engine(
    DATABASE_URL, # define o banco que sera usado na engine do sqlalchemy
    # echo=True # define se os logs do sqlalchemy serao exibidos ou nao
)

SessionLocal = sessionmaker(
    autocommit=False, # define se as transacoes serao feitas automaticamente ou nao
    autoflush=False, # define se as transacoes serao feitas automaticamente ou nao
    bind=engine # define o banco que sera usado na engine do sqlalchemy
)

Base = declarative_base() # define a base declarativa