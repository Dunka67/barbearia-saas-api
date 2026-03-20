from sqlalchemy import String, Integer, Boolean,Column, Float
from app.database import Base
from sqlalchemy.sql import expression

class Cliente(Base):
    __tablename__ = 'clientes'
    id = Column( Integer,autoincrement=True, primary_key=True)
    nome = Column(String(100))
    telefone = Column(String(100))
    status = Column(Boolean, default=True, server_default=expression.true())


class Servico(Base):
    __tablename__ = 'servicos'
    id = Column( Integer,autoincrement=True, primary_key=True)
    nome = Column(String(100))
    preco = Column(Float)
    ativo = Column(Boolean, default=True, server_default=expression.true())
