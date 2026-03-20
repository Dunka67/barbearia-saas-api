# Barbearia SaaS API

Uma API RESTful desenvolvida em Python para gerenciar as operações de backend de um sistema SaaS para barbearias. Este projeto foca em alta performance, validação rigorosa de dados e arquitetura limpa.

## Arquitetura e Decisões Técnicas

O projeto foi estruturado seguindo o padrão de separação de responsabilidades em três camadas principais, garantindo escalabilidade e facilidade de manutenção:

* **Rotas (Controllers):** Gerenciamento das requisições HTTP e injeção de dependências.
* **Schemas (Pydantic):** Validação estrita dos dados de entrada e saída (Fronteira Web).
* **Models (SQLAlchemy):** Mapeamento objeto-relacional e persistência de dados (Fronteira Banco de Dados).

## Tecnologias Utilizadas

* **Linguagem:** Python 3
* **Framework Web:** FastAPI (Alta performance e documentação interativa automática)
* **ORM:** SQLAlchemy (Gerenciamento de banco de dados relacional)
* **Validação de Dados:** Pydantic
* **Banco de Dados:** MySQL
* **Servidor ASGI:** Uvicorn
* **Gerenciamento de Variáveis de Ambiente:** python-dotenv

## Funcionalidades Implementadas (CRUD)

* **Clientes:**
    * Criação de novos clientes com validação de tipagem.
    * Listagem completa de clientes ativos.
    * Atualização de dados cadastrais.
    * Exclusão de registros.
* **Serviços:**
    * Cadastro de novos serviços do catálogo (ex: Corte, Barba).
    * Listagem de serviços filtrando exclusivamente por status ativo (disponíveis para o aplicativo).
    * Exclusão de serviços descontinuados.

## Como executar o projeto localmente

Siga os passos abaixo para rodar a API no seu ambiente de desenvolvimento.

### 1. Pré-requisitos
* Python 3.10+ instalado.
* Servidor MySQL rodando localmente (porta 3306).

### 2. Configuração do Banco de Dados
No seu gerenciador de banco de dados (MySQL Workbench, DBeaver, etc.), crie um banco de dados vazio chamado `barbearia_db`:

CREATE DATABASE barbearia_db;

### 3. Instalação e Ambiente Virtual
Clone o repositório e acesse a pasta do projeto:

Crie o ambiente virtual:
python -m venv venv

Ative o ambiente virtual (Windows):
.\venv\Scripts\activate

Instale as dependências:
pip install -r requirements.txt

### 4. Variáveis de Ambiente
Crie um arquivo chamado `.env` na raiz do projeto e configure a sua string de conexão com o banco de dados:

DATABASE_URL=mysql+pymysql://seu_usuario:sua_senha@localhost:3306/barbearia_db

### 5. Executando o Servidor
Inicie o servidor Uvicorn com o comando abaixo. O SQLAlchemy criará as tabelas automaticamente no banco de dados durante a inicialização.

python -m uvicorn app.main:app --reload

A API estará rodando em `http://127.0.0.1:8000`.
Acesse `http://127.0.0.1:8000/docs` para visualizar a documentação interativa (Swagger UI) e testar as rotas.