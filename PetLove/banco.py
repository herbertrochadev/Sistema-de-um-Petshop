import os
import sqlite3

from cliente import Cliente
from pet import Pet
from produto import Produto
from servico import Servico
from agendamento import Agendamento
import arquivos

# Caminho do arquivo do banco SQLite (fica na pasta PetLove)
CAMINHO_BANCO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "petlove.db")


def conectar():
    return sqlite3.connect(CAMINHO_BANCO)


def criar_tabelas():
    conn = conectar()
    try:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                cpf TEXT NOT NULL UNIQUE,
                telefone TEXT,
                email TEXT,
                endereco TEXT
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS pets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                especie TEXT NOT NULL,
                raca TEXT,
                idade TEXT,
                cpf_dono TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                categoria TEXT,
                preco REAL NOT NULL,
                quantidade INTEGER NOT NULL,
                marca TEXT
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS servicos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                descricao TEXT,
                preco REAL NOT NULL,
                duracao TEXT,
                categoria TEXT
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS agendamentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome_pet TEXT NOT NULL,
                cpf_dono TEXT NOT NULL,
                nome_servico TEXT NOT NULL,
                data TEXT NOT NULL,
                horario TEXT NOT NULL
            )
        """)

        conn.commit()
    finally:
        conn.close()


# ===================== CRUD CLIENTES =====================
def cadastrar_cliente(cliente):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO clientes (nome, cpf, telefone, email, endereco) VALUES (?, ?, ?, ?, ?)",
            (cliente.nome, cliente.cpf, cliente.telefone, cliente.email, cliente.endereco),
        )
        conn.commit()
    finally:
        conn.close()


def listar_clientes():
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, cpf, telefone, email, endereco FROM clientes ORDER BY id")
        linhas = cursor.fetchall()
    finally:
        conn.close()

    clientes = []
    for linha in linhas:
        clientes.append(Cliente(linha[1], linha[2], linha[3], linha[4], linha[5], id=linha[0]))
    return clientes


def buscar_cliente_por_cpf(cpf):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, nome, cpf, telefone, email, endereco FROM clientes WHERE cpf = ?",
            (cpf,),
        )
        linha = cursor.fetchone()
    finally:
        conn.close()

    if linha:
        return Cliente(linha[1], linha[2], linha[3], linha[4], linha[5], id=linha[0])
    return None


def atualizar_cliente(cliente):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE clientes
            SET nome = ?, cpf = ?, telefone = ?, email = ?, endereco = ?
            WHERE id = ?
            """,
            (cliente.nome, cliente.cpf, cliente.telefone, cliente.email, cliente.endereco, cliente.id),
        )
        conn.commit()
    finally:
        conn.close()


def excluir_cliente(id_cliente):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM clientes WHERE id = ?", (id_cliente,))
        conn.commit()
    finally:
        conn.close()


# ===================== CRUD PETS =====================
def cadastrar_pet(pet):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO pets (nome, especie, raca, idade, cpf_dono) VALUES (?, ?, ?, ?, ?)",
            (pet.nome, pet.especie, pet.raca, pet.idade, pet.cpf_dono),
        )
        conn.commit()
    finally:
        conn.close()


def listar_pets():
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, especie, raca, idade, cpf_dono FROM pets ORDER BY id")
        linhas = cursor.fetchall()
    finally:
        conn.close()

    pets = []
    for linha in linhas:
        pets.append(Pet(linha[1], linha[2], linha[3], linha[4], linha[5], id=linha[0]))
    return pets


def atualizar_pet(pet):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE pets
            SET nome = ?, especie = ?, raca = ?, idade = ?, cpf_dono = ?
            WHERE id = ?
            """,
            (pet.nome, pet.especie, pet.raca, pet.idade, pet.cpf_dono, pet.id),
        )
        conn.commit()
    finally:
        conn.close()


def excluir_pet(id_pet):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM pets WHERE id = ?", (id_pet,))
        conn.commit()
    finally:
        conn.close()


# ===================== CRUD PRODUTOS =====================
def cadastrar_produto(produto):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO produtos (nome, categoria, preco, quantidade, marca) VALUES (?, ?, ?, ?, ?)",
            (produto.nome, produto.categoria, produto.preco, produto.quantidade, produto.marca),
        )
        conn.commit()
    finally:
        conn.close()


def listar_produtos():
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, categoria, preco, quantidade, marca FROM produtos ORDER BY id")
        linhas = cursor.fetchall()
    finally:
        conn.close()

    produtos = []
    for linha in linhas:
        produtos.append(Produto(linha[1], linha[2], linha[3], linha[4], linha[5], id=linha[0]))
    return produtos


def atualizar_produto(produto):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE produtos
            SET nome = ?, categoria = ?, preco = ?, quantidade = ?, marca = ?
            WHERE id = ?
            """,
            (produto.nome, produto.categoria, produto.preco, produto.quantidade, produto.marca, produto.id),
        )
        conn.commit()
    finally:
        conn.close()


def excluir_produto(id_produto):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM produtos WHERE id = ?", (id_produto,))
        conn.commit()
    finally:
        conn.close()


# ===================== CRUD SERVIÇOS =====================
def cadastrar_servico(servico):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO servicos (nome, descricao, preco, duracao, categoria) VALUES (?, ?, ?, ?, ?)",
            (servico.nome, servico.descricao, servico.preco, servico.duracao, servico.categoria),
        )
        conn.commit()
    finally:
        conn.close()


def listar_servicos():
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, descricao, preco, duracao, categoria FROM servicos ORDER BY id")
        linhas = cursor.fetchall()
    finally:
        conn.close()

    servicos = []
    for linha in linhas:
        servicos.append(Servico(linha[1], linha[2], linha[3], linha[4], linha[5], id=linha[0]))
    return servicos


def atualizar_servico(servico):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE servicos
            SET nome = ?, descricao = ?, preco = ?, duracao = ?, categoria = ?
            WHERE id = ?
            """,
            (servico.nome, servico.descricao, servico.preco, servico.duracao, servico.categoria, servico.id),
        )
        conn.commit()
    finally:
        conn.close()


def excluir_servico(id_servico):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM servicos WHERE id = ?", (id_servico,))
        conn.commit()
    finally:
        conn.close()


# ===================== CRUD AGENDAMENTOS =====================
def cadastrar_agendamento(agendamento):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO agendamentos (nome_pet, cpf_dono, nome_servico, data, horario)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                agendamento.nome_pet,
                agendamento.cpf_dono,
                agendamento.nome_servico,
                agendamento.data,
                agendamento.horario,
            ),
        )
        conn.commit()
    finally:
        conn.close()


def listar_agendamentos():
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, nome_pet, cpf_dono, nome_servico, data, horario FROM agendamentos ORDER BY id"
        )
        linhas = cursor.fetchall()
    finally:
        conn.close()

    agendamentos = []
    for linha in linhas:
        agendamentos.append(Agendamento(linha[1], linha[2], linha[3], linha[4], linha[5], id=linha[0]))
    return agendamentos


def atualizar_agendamento(agendamento):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE agendamentos
            SET nome_pet = ?, cpf_dono = ?, nome_servico = ?, data = ?, horario = ?
            WHERE id = ?
            """,
            (
                agendamento.nome_pet,
                agendamento.cpf_dono,
                agendamento.nome_servico,
                agendamento.data,
                agendamento.horario,
                agendamento.id,
            ),
        )
        conn.commit()
    finally:
        conn.close()


def excluir_agendamento(id_agendamento):
    conn = conectar()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM agendamentos WHERE id = ?", (id_agendamento,))
        conn.commit()
    finally:
        conn.close()


# ===================== EXPORTAR PARA CSV =====================
def exportar_tudo_para_csv():
    arquivos.salvar_clientes(listar_clientes())
    arquivos.salvar_pets(listar_pets())
    arquivos.salvar_produtos(listar_produtos())
    arquivos.salvar_servicos(listar_servicos())
    arquivos.salvar_agendamentos(listar_agendamentos())
