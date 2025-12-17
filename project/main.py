# main.py
from database import engine, SessionLocal
from models import Usuario
from database import Base
import os

# Cria as tabelas no banco de dados se nao existirem
Base.metadata.create_all(bind=engine)

# Função que cria usuarios
def create_user(name, email):
    db = SessionLocal()

    if name and email:
        user = Usuario(name=name, email=email)
        db.add(user)
        db.commit()
        db.refresh(user)
        print("Usuario criado com sucesso!")
    else:
        print("Os campos name e email devem ser preenchidos.")

    db.close()  

# Função que lista todos os usuarios
def get_users():
    db = SessionLocal()
    
    users =db.query(Usuario).all()

    for user in users:
        print(user)

    db.close()

#Função que busca usuario pelo id
def get_user_by_id(user_id = int):
    db = SessionLocal()

    user = db.query(Usuario).filter(Usuario.id == user_id).first()

    if user:
        print(user)
    else:
        print(f"Usuario nao encontrado com o id {user_id}")

    db.close()

# Função que atualiza os usuarios
def update_user(user_id = int, name = str, email = str):
    db = SessionLocal()

    if user_id and name and email:
        user = db.query(Usuario).filter(Usuario.id == user_id).first()

        if user: 
            user.name = name
            user.email = email
            db.commit()
            print("Usuario atualizado com sucesso!")
        else:
            print(f"Usuario nao encontrado com o id {user_id}")

    else:
        print("Os campos id, name e email devem ser preenchidos.")

    db.close()

# Função que deleta os usuarios
def delete_user(user_id = int):
    db = SessionLocal()

    if user_id:
        user = db.query(Usuario).filter(Usuario.id == user_id).first()

        if user:
            db.delete(user)
            db.commit()
            print("Usuario deletado com sucesso!")
        else:
            print(f"Usuario nao encontrado com o id {user_id}")
    else:
        print("O campo id deve ser preenchido.")

    db.close()

if __name__ == "__main__":
    
    # Exemplo de uso das funções
    os.system("cls") # limpa a tela
    create_user("John Doe", "jRkZD@example.com")
    create_user("Marcos Silva", "w1w1w@example.com")
    create_user("Maria Silva", "r4r4r4@r4.com")
    get_users()
    get_user_by_id(1)
    update_user(1, "John Doe", "jRkZD@example.com")
    delete_user(1)
