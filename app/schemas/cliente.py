from pydantic import BaseModel

class ClienteSchema(BaseModel):
    nome : str
    telefone : str
    status: bool = True

class ServicoSchema(BaseModel):
    nome: str
    preco: float
    ativo: bool = True