# 🐾 Sistema de Gerenciamento de um Pet Shop (PetLove)

## Descrição

Sistema desenvolvido para gerenciar um pet shop (**PetLove**).
Permite cadastrar, listar, atualizar e excluir clientes, pets, produtos, serviços e agendamentos, com persistência em **arquivos CSV** (modo terminal) e **banco de dados SQLite** integrado à **interface gráfica Tkinter**.

## Sumário

- Descrição
- Sobre o Projeto
- Funcionalidades
- Tecnologias Utilizadas
- Estrutura do Projeto
- Como Executar
- Equipe
- Licença

## Sobre o Projeto

Esse sistema foi desenvolvido como projeto da disciplina de Programação Orientada a Objetos ao longo dos bimestres:
- **2º Bimestre:** Modelagem de classes POO e CRUD completo com gravação em arquivos CSV.
- **3º Bimestre:** Interface gráfica com Tkinter.
- **4º Bimestre:** Integração com banco de dados SQLite.

## Funcionalidades

- Cadastro, listagem, atualização e exclusão (CRUD) de:
  - Clientes
  - Pets (vinculados ao CPF do dono)
  - Produtos
  - Serviços
  - Agendamentos (vinculados ao pet e ao serviço)
- Persistência em arquivos CSV (`PetLove/arquivos.py` e `PetLove/main.py`)
- Persistência em banco de dados SQLite (`PetLove/banco.py`)
- Interface gráfica em Tkinter integrada ao SQLite (`PetLove/interface.py`)
- Exportação de backup do SQLite para CSV

## Tecnologias Utilizadas

- Python 3
- Programação Orientada a Objetos (POO)
- Arquivos CSV (`csv`)
- Interface Gráfica (`tkinter`)
- Banco de Dados (`sqlite3`)
- Rich (opcional no modo terminal)
- Git e GitHub

## Estrutura do Projeto

```text
PetLove/
├── interface.py     # Interface gráfica Tkinter integrada ao SQLite (sistema completo)
├── banco.py         # Criação das tabelas e CRUD em SQLite
├── arquivos.py      # Gravação e leitura de dados em arquivos CSV
├── main.py          # Menu de terminal com CRUD em arquivos CSV
├── cliente.py       # Classe Cliente
├── pet.py           # Classe Pet
├── produto.py       # Classe Produto
├── servico.py       # Classe Servico
├── agendamento.py   # Classe Agendamento
└── petshop.py       # Classe Petshop
```

## Como Executar

### Interface Gráfica + SQLite (Sistema Completo)
```bash
python PetLove/interface.py
```

### Menu no Terminal + Arquivos CSV
```bash
python PetLove/main.py
```

## Status do Projeto

- Concluído (CRUD com arquivos CSV, interface gráfica Tkinter e integração com SQLite).

## Equipe

- Herbert Wellington da Rocha
- Ana Luisa Português de Lima
- Maria Clara Lima
- Estela Joaquina
- Eduarda Camylla

## Licença

MIT License
