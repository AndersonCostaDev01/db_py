# models.py
from sqlalchemy import Column, Integer, String # importa os modulos de coluna, inteiro e string do sqlalchemy
from database import Base # importa a base declarativa que ja avia sido criando de antemão no database.py

class Usuario(Base): # define a classe usuario que herda Base para que a biblioteca façça a tabela por debaixo dos panos 

    __tablename__ = "usuarios" #define o nome da tabela

    # define a coluna id como as caracteristicas informadas no corpo da coluna
    id = Column(
        Integer, 
        primary_key=True, 
        index=True
    )
     
    # define a coluna name como as caracteristicas informadas no corpo da coluna
    name = Column(
        String,
        nullable=False
    )
     
    # define a coluna email como as caracteristicas informadas no corpo da coluna
    email = Column(
        String,
        unique=True,
        nullable=False
    )

    # define o metodo de representação da classe que retorna esta string sempre que for chamado dentro de um print()
    def __repr__(self):
        return f"<Usuario de id: {self.id}, name: {self.name}, email: {self.email}\n>"