# 🐾 MedPet — Sistema Web de Gestão para Clínica Veterinária

Projeto desenvolvido para a disciplina **Análise e Projeto de Sistemas (APS)**, com o objetivo de construir um sistema web simples, funcional e bem estruturado para auxiliar na gestão básica de uma clínica veterinária.

O sistema será desenvolvido com **FastAPI** no backend e **Streamlit** no frontend, seguindo a proposta do trabalho de criar uma aplicação web completa, com API, interface, banco de dados, documentação e organização baseada em boas práticas de Engenharia de Software.

---

## 📌 Sobre o Projeto

O **MedPet** tem como finalidade centralizar informações importantes de uma clínica veterinária, reduzindo controles manuais e facilitando o cadastro, consulta e organização de dados de clientes, pets e atendimentos.

Nesta primeira versão, o foco será entregar um sistema básico, coerente com o escopo acadêmico, contendo as funcionalidades essenciais para apresentação e validação do projeto.

---

## 🎯 Objetivo

Desenvolver uma aplicação web para gestão veterinária que permita:

- Cadastrar e consultar clientes;
- Cadastrar pets vinculados aos seus tutores;
- Registrar atendimentos veterinários;
- Organizar informações básicas da clínica;
- Demonstrar integração entre frontend, backend e banco de dados;
- Aplicar conceitos de Engenharia de Software, UML e padrões de projeto.

---

## 👥 Público-Alvo

O sistema é destinado a pequenas clínicas veterinárias, atendentes, veterinários e administradores que precisam organizar dados de clientes, animais e atendimentos de forma simples e centralizada.

---

## 👤 Perfis de Usuário

### Administrador
Responsável por gerenciar o sistema, visualizar dados gerais e manter os cadastros principais.

### Atendente
Responsável por cadastrar clientes, pets e consultar informações básicas.

### Veterinário
Responsável por registrar atendimentos, histórico clínico e observações sobre os pets.

---

## ✅ Funcionalidades do Sistema

### Clientes
- Cadastro de clientes/tutores;
- Listagem de clientes cadastrados;
- Atualização de dados cadastrais;
- Remoção de clientes, quando necessário.

### Pets
- Cadastro de pets;
- Associação de pets aos seus respectivos tutores;
- Consulta de informações como nome, espécie, raça, idade e observações;
- Atualização e exclusão de registros.

### Atendimentos
- Registro de atendimentos veterinários;
- Histórico de atendimentos por pet;
- Descrição do motivo da consulta;
- Observações clínicas básicas;
- Data do atendimento.

### Usuários e Autenticação
- Cadastro de usuários do sistema;
- Login com autenticação;
- Controle básico de acesso por perfil.

### Relatórios Simples
- Consulta de clientes cadastrados;
- Consulta de pets por tutor;
- Consulta de atendimentos registrados.

---

## 🧱 Tecnologias Utilizadas

- **Python** — linguagem principal do projeto;
- **FastAPI** — criação da API REST;
- **Streamlit** — construção da interface web;
- **SQLAlchemy** — ORM para comunicação com o banco de dados;
- **SQLite** — banco de dados utilizado na versão inicial;
- **Pydantic** — validação dos dados da API;
- **Pytest** — testes automatizados;
- **JWT** — autenticação e segurança;
- **Git/GitHub** — versionamento e entrega do projeto.

---

## 🏗️ Arquitetura do Sistema

O projeto será dividido em três camadas principais:

1. **Frontend**  
   Interface web desenvolvida em Streamlit, responsável por exibir telas, formulários e tabelas para o usuário.

2. **Backend**  
   API REST desenvolvida em FastAPI, responsável pelas regras de negócio, autenticação e endpoints do sistema.

3. **Banco de Dados**  
   Camada de persistência responsável por armazenar usuários, clientes, pets e atendimentos.

A comunicação entre frontend e backend será feita via requisições HTTP utilizando dados no formato JSON.

---

## 📂 Estrutura do Projeto

```text
MedPet/
│
├── backend/                  # API Rest com FastAPI
│   ├── app/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models/           # Tabelas do banco de dados
│   │   │   ├── __init__.py
│   │   │   ├── usuario.py
│   │   │   ├── animal.py
│   │   │   └── consulta.py
│   │   ├── schemas/          # Validação de dados (Pydantic)
│   │   │   ├── __init__.py
│   │   │   ├── usuario_schema.py
│   │   │   ├── animal_schema.py
│   │   │   └── consulta_schema.py
│   │   ├── routes/           # Endpoints da API
│   │   │   ├── __init__.py
│   │   │   ├── usuario_routes.py
│   │   │   ├── animal_routes.py
│   │   │   └── consulta_routes.py
│   │   ├── services/         # Regras de negócio
│   │   │   ├── __init__.py
│   │   │   ├── usuario_service.py
│   │   │   ├── animal_service.py
│   │   │   └── consulta_service.py
│   │   └── repositories/     # Operações no banco de dados
│   │       ├── __init__.py
│   │       ├── usuario_repository.py
│   │       ├── animal_repository.py
│   │       └── consulta_repository.py
│   │
│   ├── tests/                # Testes automatizados
│   │   ├── __init__.py
│   │   └── test_api.py
│   │
│   └── requirements.txt      # Dependências do backend
│
├── frontend/                 # Interface Web com Streamlit
│   ├── app.py
│   └── requirements.txt      # Dependências do frontend
│
├── docs/                     # Documentação do projeto
│   ├── requisitos.md
│   ├── casos-de-uso.md
│   ├── roteiro-apresentacao.md
│   └── diagramas/
│
├── README.md                 # Documentação principal
├── docker-compose.yml        # Configuração para containers
└── .gitignore
```

---

## 🔗 Principais Endpoints da API

### Autenticação
```http
POST /auth/login
POST /auth/register
```

### Clientes
```http
GET    /clientes
POST   /clientes
GET    /clientes/{id}
PUT    /clientes/{id}
DELETE /clientes/{id}
```

### Pets
```http
GET    /pets
POST   /pets
GET    /pets/{id}
PUT    /pets/{id}
DELETE /pets/{id}
```

### Atendimentos
```http
GET    /atendimentos
POST   /atendimentos
GET    /atendimentos/{id}
PUT    /atendimentos/{id}
DELETE /atendimentos/{id}
```

---

## 📋 Requisitos Funcionais

| Código | Requisito | Descrição |
|---|---|---|
| RF01 | Cadastrar usuário | Permitir o cadastro de usuários do sistema. |
| RF02 | Autenticar usuário | Permitir login com validação de credenciais. |
| RF03 | Gerenciar clientes | Permitir cadastrar, listar, editar e excluir clientes. |
| RF04 | Gerenciar pets | Permitir cadastrar, listar, editar e excluir pets. |
| RF05 | Vincular pet ao tutor | Associar cada pet a um cliente responsável. |
| RF06 | Gerenciar atendimentos | Permitir registrar e consultar atendimentos veterinários. |
| RF07 | Consultar histórico | Permitir visualizar atendimentos anteriores de um pet. |
| RF08 | Emitir consultas simples | Permitir listagens e filtros básicos. |

---

## 🔒 Requisitos Não Funcionais

| Código | Requisito | Descrição |
|---|---|---|
| RNF01 | Usabilidade | A interface deve ser simples e intuitiva. |
| RNF02 | Segurança | O sistema deve possuir autenticação de usuários. |
| RNF03 | Organização | O código deve ser modular e separado por responsabilidades. |
| RNF04 | Desempenho | As consultas principais devem responder de forma rápida. |
| RNF05 | Manutenibilidade | A estrutura deve facilitar futuras melhorias. |
| RNF06 | Documentação | A API deve possuir documentação via Swagger/FastAPI. |

---

## 🧩 Padrões de Projeto Aplicados

### MVC Adaptado
Separação entre interface, rotas, regras de negócio e modelos.

### Repository
Isolamento da lógica de acesso ao banco de dados.

### Service Layer
Separação das regras de negócio em serviços específicos.

---

## 🧪 Testes

Os testes serão realizados de duas formas:

### Testes Manuais
- Validação dos endpoints pela documentação Swagger;
- Testes de cadastro, edição, listagem e exclusão;
- Verificação do fluxo entre Streamlit e FastAPI.

### Testes Automatizados
- Testes com Pytest para validar os principais endpoints;
- Verificação de respostas esperadas;
- Testes de erros, como registros inexistentes ou dados inválidos.

Exemplos de cenários:

| ID | Cenário | Resultado Esperado |
|---|---|---|
| CT01 | Login com dados válidos | Usuário autenticado com sucesso |
| CT02 | Cadastro de cliente válido | Cliente salvo no banco |
| CT03 | Cadastro de pet sem tutor | Erro de validação |
| CT04 | Consulta de atendimentos | Lista de atendimentos retornada |

---

## ▶️ Como Executar o Projeto

> **Dica:** Para simplificar a execução em projetos acadêmicos e não se preocupar com conflitos, o passo a passo abaixo usa a instalação direta (sem criar ambiente virtual/venv), visando facilitar a inicialização. 

### 1. Clone o repositório

```bash
git clone https://github.com/GuiCodeLabs/MedPet.git
cd MedPet
```

### 2. Instale as dependências

Instale os pacotes necessários tanto do Backend quanto do Frontend:

```bash
pip install -r backend/requirements.txt
pip install -r frontend/requirements.txt
```

### 3. Execute o Backend (FastAPI)

No seu terminal, navegue para a pasta do backend e inicie o servidor:

```bash
cd backend
uvicorn app.main:app --reload
```

- **Acesso à API:** `http://localhost:8000`
- **Documentação Swagger:** `http://localhost:8000/docs`

### 4. Execute o Frontend (Streamlit)

Abra um **novo terminal** (mantenha a aba anterior com o backend rodando), navegue para a pasta frontend e inicie a interface:

```bash
cd frontend
streamlit run app.py
```

- **Acesso à Interface Web:** `http://localhost:8501`

---

## 👨‍💻 Divisão da Equipe

A divisão das tarefas foi pensada para que todos possam participar do planejamento, backend e frontend:

| Integrante | Papel e Responsabilidades Principais |
| :--- | :--- |
| **Guilherme** | Backend base, estrutura do banco de dados e autenticação |
| **Arllan** | Módulos de tutores, pets e diagramas UML |
| **Pedro H.** | Frontend Streamlit e integração com a API |
| **Pedro Antonio**| Consultas, prontuários, relatórios, testes e documentação/README |

---

## 📄 Documentação do Projeto

A documentação deve conter:

- Escopo do sistema;
- Requisitos funcionais e não funcionais;
- Casos de uso;
- Diagrama de classes;
- Diagrama de atividades;
- Diagrama de sequência;
- Estrutura da API;
- README no GitHub.

---

## 🚀 Roadmap

### Versão Inicial
- [x] Definição do tema do projeto;
- [x] Definição do escopo básico;
- [x] Estruturação do README;
- [ ] Criação dos diagramas UML;
- [ ] Implementação do backend;
- [ ] Implementação do frontend;
- [ ] Integração entre API e interface;
- [ ] Testes básicos;
- [ ] Deploy ou demonstração local.

### Melhorias Futuras
- [ ] Controle de estoque de medicamentos;
- [ ] Controle de vacinas;
- [ ] Relatórios avançados;
- [ ] Módulo financeiro;
- [ ] Notificações para tutores;
- [ ] Integração com WhatsApp;
- [ ] Deploy em nuvem.

---

## 📚 Referências

- Documentação oficial do FastAPI;
- Documentação oficial do Streamlit;
- SQLAlchemy ORM;
- Material da disciplina de Análise e Projeto de Sistemas;
- Conceitos de UML e Engenharia de Software.

---

## 👥 Equipe

Projeto desenvolvido por:

- Guilherme;
- Arllan;
- Pedro H.;
- Pedro Antonio.

---

## 📌 Status do Projeto

🚧 Em fase de planejamento e estruturação do escopo.

---

## 🐾 MedPet

Sistema simples, organizado e funcional para apoiar a gestão básica de uma clínica veterinária.
