import csv
import os

from cliente import Cliente
from pet import Pet
from produto import Produto
from servico import Servico
from agendamento import Agendamento

# Pasta onde os arquivos CSV serão salvos
PASTA_DADOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados")


def garantir_pasta():
    if not os.path.exists(PASTA_DADOS):
        os.makedirs(PASTA_DADOS)


def caminho_arquivo(nome_arquivo):
    garantir_pasta()
    return os.path.join(PASTA_DADOS, nome_arquivo)


# ===================== CLIENTES =====================
def salvar_clientes(clientes):
    caminho = caminho_arquivo("clientes.csv")
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(["nome", "cpf", "telefone", "email", "endereco"])
        for c in clientes:
            escritor.writerow([c.nome, c.cpf, c.telefone, c.email, c.endereco])


def carregar_clientes():
    caminho = caminho_arquivo("clientes.csv")
    clientes = []
    if not os.path.exists(caminho):
        return clientes

    with open(caminho, "r", newline="", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo, delimiter=";")
        next(leitor, None)  # Pula o cabeçalho
        for linha in leitor:
            if len(linha) >= 5:
                clientes.append(Cliente(linha[0], linha[1], linha[2], linha[3], linha[4]))
    return clientes


# ===================== PETS =====================
def salvar_pets(pets):
    caminho = caminho_arquivo("pets.csv")
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(["nome", "especie", "raca", "idade", "cpf_dono"])
        for p in pets:
            escritor.writerow([p.nome, p.especie, p.raca, p.idade, p.cpf_dono])


def carregar_pets():
    caminho = caminho_arquivo("pets.csv")
    pets = []
    if not os.path.exists(caminho):
        return pets

    with open(caminho, "r", newline="", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo, delimiter=";")
        next(leitor, None)
        for linha in leitor:
            if len(linha) >= 5:
                pets.append(Pet(linha[0], linha[1], linha[2], linha[3], linha[4]))
    return pets


# ===================== PRODUTOS =====================
def salvar_produtos(produtos):
    caminho = caminho_arquivo("produtos.csv")
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(["nome", "categoria", "preco", "quantidade", "marca"])
        for p in produtos:
            escritor.writerow([p.nome, p.categoria, p.preco, p.quantidade, p.marca])


def carregar_produtos():
    caminho = caminho_arquivo("produtos.csv")
    produtos = []
    if not os.path.exists(caminho):
        return produtos

    with open(caminho, "r", newline="", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo, delimiter=";")
        next(leitor, None)
        for linha in leitor:
            if len(linha) >= 5:
                produtos.append(Produto(linha[0], linha[1], linha[2], linha[3], linha[4]))
    return produtos


# ===================== SERVIÇOS =====================
def salvar_servicos(servicos):
    caminho = caminho_arquivo("servicos.csv")
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(["nome", "descricao", "preco", "duracao", "categoria"])
        for s in servicos:
            escritor.writerow([s.nome, s.descricao, s.preco, s.duracao, s.categoria])


def carregar_servicos():
    caminho = caminho_arquivo("servicos.csv")
    servicos = []
    if not os.path.exists(caminho):
        return servicos

    with open(caminho, "r", newline="", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo, delimiter=";")
        next(leitor, None)
        for linha in leitor:
            if len(linha) >= 5:
                servicos.append(Servico(linha[0], linha[1], linha[2], linha[3], linha[4]))
    return servicos


# ===================== AGENDAMENTOS =====================
def salvar_agendamentos(agendamentos):
    caminho = caminho_arquivo("agendamentos.csv")
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(["nome_pet", "cpf_dono", "nome_servico", "data", "horario"])
        for a in agendamentos:
            escritor.writerow([a.nome_pet, a.cpf_dono, a.nome_servico, a.data, a.horario])


def carregar_agendamentos():
    caminho = caminho_arquivo("agendamentos.csv")
    agendamentos = []
    if not os.path.exists(caminho):
        return agendamentos

    with open(caminho, "r", newline="", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo, delimiter=";")
        next(leitor, None)
        for linha in leitor:
            if len(linha) >= 5:
                agendamentos.append(Agendamento(linha[0], linha[1], linha[2], linha[3], linha[4]))
    return agendamentos


# ===================== CARREGAR / SALVAR TUDO =====================
def carregar_tudo(petshop):
    petshop.clientes = carregar_clientes()
    petshop.pets = carregar_pets()
    petshop.produtos = carregar_produtos()
    petshop.servicos = carregar_servicos()
    petshop.agendamentos = carregar_agendamentos()


def salvar_tudo(petshop):
    salvar_clientes(petshop.clientes)
    salvar_pets(petshop.pets)
    salvar_produtos(petshop.produtos)
    salvar_servicos(petshop.servicos)
    salvar_agendamentos(petshop.agendamentos)
