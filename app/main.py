from fastapi import FastAPI, Depends, HTTPException
from app.schemas.cliente import ClienteSchema, ServicoSchema
from app.database import Base, engine, get_db
from app.models.cliente import Cliente, Servico
from sqlalchemy.orm import Session

Base.metadata.create_all(engine)
app = FastAPI(title='Barbearia API')

@app.post('/cliente')
def novo_cliente(cliente: ClienteSchema, db:Session = Depends(get_db)):
    novo_cliente_db = Cliente(
        nome=cliente.nome,
        telefone = cliente.telefone,
        status = cliente.status
        )
    
    db.add(novo_cliente_db)

    db.commit()

    db.refresh(novo_cliente_db)
    return {'mensagem':'cliente salvo no banco de dados', 'dados':novo_cliente_db}

@app.get('/clientes')
def listar_clientes(db:Session = Depends(get_db)):
    lista_clientes = db.query(Cliente).all()
    return lista_clientes

@app.put('/cliente/{cliente_id}')
def editar_cliente(cliente_id: int, cliente: ClienteSchema, db: Session = Depends(get_db)):
    registro_cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if not registro_cliente:
        raise HTTPException(status_code=404, detail='Cliente inxistente no banco de dados')
    data_cliente = cliente.model_dump(exclude_unset=True)
    for key, value in data_cliente.items():
        setattr(registro_cliente, key, value)

    db.commit()
    db.refresh(registro_cliente)
    return registro_cliente

@app.delete('/cliente/{cliente_id}')
def deletar_cliente(cliente_id: int, db:Session = Depends(get_db)):
    registro_cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if not registro_cliente:
        raise HTTPException(status_code=404, detail='Cliente inxistente no banco de dados')
    db.delete(registro_cliente)
    db.commit()
    return {'mensage': 'Cliente deletado com Sucesso!'}

#Servicos
@app.get('/servicos/disponiveis')
def servicos_ativos(db:Session = Depends(get_db)):
    lista_servico = db.query(Servico).filter(Servico.ativo == True).all()
    return lista_servico

@app.post('/servico')
def novos_sevico(servico: ServicoSchema, db: Session = Depends(get_db)):
    novo_servico_db = Servico(
        nome = servico.nome,
        preco = servico.preco,
        ativo = servico.ativo
    )
    db.add(novo_servico_db)

    db.commit()
    db.refresh(novo_servico_db)
    return {'mensagem': 'Novo serviço adicionado com sucesso', 'dados':'{novo_servico_db}'}

@app.delete('/servico/{id}')
def del_servico(id: int, db: Session = Depends(get_db)):
    registro_servico = db.query(Servico).filter(Servico.id == id).first()
    if not registro_servico:
        raise HTTPException(status_code=404, detail='Serviço inexistente!')
    db.delete(registro_servico)
    db.commit()
    return{'mensagem': 'Serviço deletado com Sucesso!'}
