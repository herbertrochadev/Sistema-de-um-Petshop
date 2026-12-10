import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

from cliente import Cliente
from pet import Pet
from produto import Produto
from servico import Servico
from agendamento import Agendamento
import banco


# Cores simples para deixar a interface organizada
COR_FUNDO = "#f4f6f8"
COR_TOPO = "#2b6cb0"
COR_BOTAO = "#3182ce"
COR_VERDE = "#2f855a"
COR_LARANJA = "#dd6b20"
COR_VERMELHO = "#c53030"
COR_CINZA = "#718096"


def maximizar_janela(janela):
    try:
        janela.state("zoomed")
    except tk.TclError:
        largura = janela.winfo_screenwidth()
        altura = janela.winfo_screenheight()
        janela.geometry(f"{largura}x{altura}+0+0")


# ============================================================
# TELA DE CLIENTES
# ============================================================
def abrir_tela_clientes(janela_pai, ao_fechar):
    janela = tk.Toplevel(janela_pai)
    janela.title("PetLove - Clientes")
    janela.configure(bg=COR_FUNDO)
    maximizar_janela(janela)

    id_selecionado = [None]

    frame_form = tk.LabelFrame(janela, text="Dados do Cliente", bg=COR_FUNDO, padx=10, pady=10)
    frame_form.pack(fill="x", padx=15, pady=10)

    tk.Label(frame_form, text="Nome:", bg=COR_FUNDO).grid(row=0, column=0, sticky="w", pady=4)
    entry_nome = tk.Entry(frame_form, width=32)
    entry_nome.grid(row=0, column=1, padx=5, pady=4)

    tk.Label(frame_form, text="CPF:", bg=COR_FUNDO).grid(row=0, column=2, sticky="w", pady=4)
    entry_cpf = tk.Entry(frame_form, width=25)
    entry_cpf.grid(row=0, column=3, padx=5, pady=4)

    tk.Label(frame_form, text="Telefone:", bg=COR_FUNDO).grid(row=1, column=0, sticky="w", pady=4)
    entry_telefone = tk.Entry(frame_form, width=32)
    entry_telefone.grid(row=1, column=1, padx=5, pady=4)

    tk.Label(frame_form, text="Email:", bg=COR_FUNDO).grid(row=1, column=2, sticky="w", pady=4)
    entry_email = tk.Entry(frame_form, width=25)
    entry_email.grid(row=1, column=3, padx=5, pady=4)

    tk.Label(frame_form, text="Endereço:", bg=COR_FUNDO).grid(row=2, column=0, sticky="w", pady=4)
    entry_endereco = tk.Entry(frame_form, width=68)
    entry_endereco.grid(row=2, column=1, columnspan=3, sticky="w", padx=5, pady=4)

    def limpar_campos():
        id_selecionado[0] = None
        entry_nome.delete(0, tk.END)
        entry_cpf.delete(0, tk.END)
        entry_telefone.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        entry_endereco.delete(0, tk.END)
        tabela.selection_remove(tabela.selection())

    def atualizar_tabela():
        for item in tabela.get_children():
            tabela.delete(item)
        for c in banco.listar_clientes():
            tabela.insert("", tk.END, values=(c.id, c.nome, c.cpf, c.telefone, c.email, c.endereco))

    def cadastrar():
        nome = entry_nome.get().strip()
        cpf = entry_cpf.get().strip()
        telefone = entry_telefone.get().strip()
        email = entry_email.get().strip()
        endereco = entry_endereco.get().strip()

        if not nome or not cpf:
            messagebox.showwarning("Atenção", "Preencha pelo menos Nome e CPF.", parent=janela)
            return

        cliente = Cliente(nome, cpf, telefone, email, endereco)
        try:
            banco.cadastrar_cliente(cliente)
            messagebox.showinfo("Sucesso", "Cliente cadastrado com sucesso!", parent=janela)
            limpar_campos()
            atualizar_tabela()
            ao_fechar()
        except sqlite3.IntegrityError:
            messagebox.showerror("Erro", "Já existe um cliente cadastrado com esse CPF.", parent=janela)

    def atualizar():
        if id_selecionado[0] is None:
            messagebox.showwarning("Atenção", "Selecione um cliente na lista para atualizar.", parent=janela)
            return

        nome = entry_nome.get().strip()
        cpf = entry_cpf.get().strip()
        telefone = entry_telefone.get().strip()
        email = entry_email.get().strip()
        endereco = entry_endereco.get().strip()

        if not nome or not cpf:
            messagebox.showwarning("Atenção", "Preencha pelo menos Nome e CPF.", parent=janela)
            return

        cliente = Cliente(nome, cpf, telefone, email, endereco, id=id_selecionado[0])
        try:
            banco.atualizar_cliente(cliente)
            messagebox.showinfo("Sucesso", "Cliente atualizado com sucesso!", parent=janela)
            limpar_campos()
            atualizar_tabela()
            ao_fechar()
        except sqlite3.IntegrityError:
            messagebox.showerror("Erro", "Esse CPF já pertence a outro cliente.", parent=janela)

    def excluir():
        if id_selecionado[0] is None:
            messagebox.showwarning("Atenção", "Selecione um cliente na lista para excluir.", parent=janela)
            return

        confirmar = messagebox.askyesno("Confirmar", "Deseja realmente excluir este cliente?", parent=janela)
        if confirmar:
            banco.excluir_cliente(id_selecionado[0])
            messagebox.showinfo("Sucesso", "Cliente excluído com sucesso!", parent=janela)
            limpar_campos()
            atualizar_tabela()
            ao_fechar()

    def selecionar_linha(event):
        selecao = tabela.selection()
        if not selecao:
            return
        valores = tabela.item(selecao[0], "values")
        id_selecionado[0] = int(valores[0])

        entry_nome.delete(0, tk.END)
        entry_nome.insert(0, valores[1])
        entry_cpf.delete(0, tk.END)
        entry_cpf.insert(0, valores[2])
        entry_telefone.delete(0, tk.END)
        entry_telefone.insert(0, valores[3])
        entry_email.delete(0, tk.END)
        entry_email.insert(0, valores[4])
        entry_endereco.delete(0, tk.END)
        entry_endereco.insert(0, valores[5])

    frame_botoes = tk.Frame(janela, bg=COR_FUNDO)
    frame_botoes.pack(pady=5)

    tk.Button(frame_botoes, text="Cadastrar", width=12, bg=COR_VERDE, fg="white", command=cadastrar).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Atualizar", width=12, bg=COR_LARANJA, fg="white", command=atualizar).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Excluir", width=12, bg=COR_VERMELHO, fg="white", command=excluir).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Limpar", width=12, bg=COR_CINZA, fg="white", command=limpar_campos).pack(side="left", padx=5)

    frame_tabela = tk.Frame(janela, bg=COR_FUNDO)
    frame_tabela.pack(fill="both", expand=True, padx=15, pady=10)

    colunas = ("id", "nome", "cpf", "telefone", "email", "endereco")
    tabela = ttk.Treeview(frame_tabela, columns=colunas, show="headings")
    tabela.heading("id", text="ID")
    tabela.heading("nome", text="Nome")
    tabela.heading("cpf", text="CPF")
    tabela.heading("telefone", text="Telefone")
    tabela.heading("email", text="Email")
    tabela.heading("endereco", text="Endereço")

    tabela.column("id", width=40, anchor="center")
    tabela.column("nome", width=150)
    tabela.column("cpf", width=110)
    tabela.column("telefone", width=110)
    tabela.column("email", width=160)
    tabela.column("endereco", width=180)

    scroll = ttk.Scrollbar(frame_tabela, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=scroll.set)
    tabela.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")

    tabela.bind("<<TreeviewSelect>>", selecionar_linha)
    atualizar_tabela()


# ============================================================
# TELA DE PETS
# ============================================================
def abrir_tela_pets(janela_pai, ao_fechar):
    janela = tk.Toplevel(janela_pai)
    janela.title("PetLove - Pets")
    janela.configure(bg=COR_FUNDO)
    maximizar_janela(janela)

    id_selecionado = [None]

    frame_form = tk.LabelFrame(janela, text="Dados do Pet", bg=COR_FUNDO, padx=10, pady=10)
    frame_form.pack(fill="x", padx=15, pady=10)

    tk.Label(frame_form, text="Nome do Pet:", bg=COR_FUNDO).grid(row=0, column=0, sticky="w", pady=4)
    entry_nome = tk.Entry(frame_form, width=28)
    entry_nome.grid(row=0, column=1, padx=5, pady=4)

    tk.Label(frame_form, text="Espécie:", bg=COR_FUNDO).grid(row=0, column=2, sticky="w", pady=4)
    entry_especie = tk.Entry(frame_form, width=25)
    entry_especie.grid(row=0, column=3, padx=5, pady=4)

    tk.Label(frame_form, text="Raça:", bg=COR_FUNDO).grid(row=1, column=0, sticky="w", pady=4)
    entry_raca = tk.Entry(frame_form, width=28)
    entry_raca.grid(row=1, column=1, padx=5, pady=4)

    tk.Label(frame_form, text="Idade:", bg=COR_FUNDO).grid(row=1, column=2, sticky="w", pady=4)
    entry_idade = tk.Entry(frame_form, width=25)
    entry_idade.grid(row=1, column=3, padx=5, pady=4)

    tk.Label(frame_form, text="Dono (CPF - Nome):", bg=COR_FUNDO).grid(row=2, column=0, sticky="w", pady=4)
    combo_dono = ttk.Combobox(frame_form, width=50, state="readonly")
    combo_dono.grid(row=2, column=1, columnspan=3, sticky="w", padx=5, pady=4)

    def carregar_donos():
        clientes = banco.listar_clientes()
        opcoes = [f"{c.cpf} - {c.nome}" for c in clientes]
        combo_dono["values"] = opcoes

    def extrair_cpf(texto):
        if " - " in texto:
            return texto.split(" - ")[0].strip()
        return texto.strip()

    def limpar_campos():
        id_selecionado[0] = None
        entry_nome.delete(0, tk.END)
        entry_especie.delete(0, tk.END)
        entry_raca.delete(0, tk.END)
        entry_idade.delete(0, tk.END)
        combo_dono.set("")
        tabela.selection_remove(tabela.selection())

    def atualizar_tabela():
        for item in tabela.get_children():
            tabela.delete(item)
        for p in banco.listar_pets():
            tabela.insert("", tk.END, values=(p.id, p.nome, p.especie, p.raca, p.idade, p.cpf_dono))

    def cadastrar():
        nome = entry_nome.get().strip()
        especie = entry_especie.get().strip()
        raca = entry_raca.get().strip()
        idade = entry_idade.get().strip()
        cpf_dono = extrair_cpf(combo_dono.get())

        if not nome or not especie or not cpf_dono:
            messagebox.showwarning("Atenção", "Preencha Nome, Espécie e escolha o Dono.", parent=janela)
            return

        if banco.buscar_cliente_por_cpf(cpf_dono) is None:
            messagebox.showerror("Erro", "Cliente não encontrado. Cadastre o cliente primeiro.", parent=janela)
            return

        pet = Pet(nome, especie, raca, idade, cpf_dono)
        banco.cadastrar_pet(pet)
        messagebox.showinfo("Sucesso", "Pet cadastrado com sucesso!", parent=janela)
        limpar_campos()
        atualizar_tabela()
        ao_fechar()

    def atualizar():
        if id_selecionado[0] is None:
            messagebox.showwarning("Atenção", "Selecione um pet na lista para atualizar.", parent=janela)
            return

        nome = entry_nome.get().strip()
        especie = entry_especie.get().strip()
        raca = entry_raca.get().strip()
        idade = entry_idade.get().strip()
        cpf_dono = extrair_cpf(combo_dono.get())

        if not nome or not especie or not cpf_dono:
            messagebox.showwarning("Atenção", "Preencha Nome, Espécie e escolha o Dono.", parent=janela)
            return

        pet = Pet(nome, especie, raca, idade, cpf_dono, id=id_selecionado[0])
        banco.atualizar_pet(pet)
        messagebox.showinfo("Sucesso", "Pet atualizado com sucesso!", parent=janela)
        limpar_campos()
        atualizar_tabela()
        ao_fechar()

    def excluir():
        if id_selecionado[0] is None:
            messagebox.showwarning("Atenção", "Selecione um pet na lista para excluir.", parent=janela)
            return

        confirmar = messagebox.askyesno("Confirmar", "Deseja realmente excluir este pet?", parent=janela)
        if confirmar:
            banco.excluir_pet(id_selecionado[0])
            messagebox.showinfo("Sucesso", "Pet excluído com sucesso!", parent=janela)
            limpar_campos()
            atualizar_tabela()
            ao_fechar()

    def selecionar_linha(event):
        selecao = tabela.selection()
        if not selecao:
            return
        valores = tabela.item(selecao[0], "values")
        id_selecionado[0] = int(valores[0])

        entry_nome.delete(0, tk.END)
        entry_nome.insert(0, valores[1])
        entry_especie.delete(0, tk.END)
        entry_especie.insert(0, valores[2])
        entry_raca.delete(0, tk.END)
        entry_raca.insert(0, valores[3])
        entry_idade.delete(0, tk.END)
        entry_idade.insert(0, valores[4])

        cpf = valores[5]
        for opcao in combo_dono["values"]:
            if opcao.startswith(cpf + " - "):
                combo_dono.set(opcao)
                break
        else:
            combo_dono.set(cpf)

    frame_botoes = tk.Frame(janela, bg=COR_FUNDO)
    frame_botoes.pack(pady=5)

    tk.Button(frame_botoes, text="Cadastrar", width=12, bg=COR_VERDE, fg="white", command=cadastrar).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Atualizar", width=12, bg=COR_LARANJA, fg="white", command=atualizar).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Excluir", width=12, bg=COR_VERMELHO, fg="white", command=excluir).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Limpar", width=12, bg=COR_CINZA, fg="white", command=limpar_campos).pack(side="left", padx=5)

    frame_tabela = tk.Frame(janela, bg=COR_FUNDO)
    frame_tabela.pack(fill="both", expand=True, padx=15, pady=10)

    colunas = ("id", "nome", "especie", "raca", "idade", "cpf_dono")
    tabela = ttk.Treeview(frame_tabela, columns=colunas, show="headings")
    tabela.heading("id", text="ID")
    tabela.heading("nome", text="Nome")
    tabela.heading("especie", text="Espécie")
    tabela.heading("raca", text="Raça")
    tabela.heading("idade", text="Idade")
    tabela.heading("cpf_dono", text="CPF do Dono")

    tabela.column("id", width=40, anchor="center")
    tabela.column("nome", width=140)
    tabela.column("especie", width=120)
    tabela.column("raca", width=140)
    tabela.column("idade", width=80, anchor="center")
    tabela.column("cpf_dono", width=140)

    scroll = ttk.Scrollbar(frame_tabela, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=scroll.set)
    tabela.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")

    tabela.bind("<<TreeviewSelect>>", selecionar_linha)
    carregar_donos()
    atualizar_tabela()


# ============================================================
# TELA DE PRODUTOS
# ============================================================
def abrir_tela_produtos(janela_pai, ao_fechar):
    janela = tk.Toplevel(janela_pai)
    janela.title("PetLove - Produtos")
    janela.configure(bg=COR_FUNDO)
    maximizar_janela(janela)

    id_selecionado = [None]

    frame_form = tk.LabelFrame(janela, text="Dados do Produto", bg=COR_FUNDO, padx=10, pady=10)
    frame_form.pack(fill="x", padx=15, pady=10)

    tk.Label(frame_form, text="Nome:", bg=COR_FUNDO).grid(row=0, column=0, sticky="w", pady=4)
    entry_nome = tk.Entry(frame_form, width=30)
    entry_nome.grid(row=0, column=1, padx=5, pady=4)

    tk.Label(frame_form, text="Categoria:", bg=COR_FUNDO).grid(row=0, column=2, sticky="w", pady=4)
    entry_categoria = tk.Entry(frame_form, width=25)
    entry_categoria.grid(row=0, column=3, padx=5, pady=4)

    tk.Label(frame_form, text="Preço (R$):", bg=COR_FUNDO).grid(row=1, column=0, sticky="w", pady=4)
    entry_preco = tk.Entry(frame_form, width=30)
    entry_preco.grid(row=1, column=1, padx=5, pady=4)

    tk.Label(frame_form, text="Quantidade:", bg=COR_FUNDO).grid(row=1, column=2, sticky="w", pady=4)
    entry_quantidade = tk.Entry(frame_form, width=25)
    entry_quantidade.grid(row=1, column=3, padx=5, pady=4)

    tk.Label(frame_form, text="Marca:", bg=COR_FUNDO).grid(row=2, column=0, sticky="w", pady=4)
    entry_marca = tk.Entry(frame_form, width=30)
    entry_marca.grid(row=2, column=1, padx=5, pady=4)

    def limpar_campos():
        id_selecionado[0] = None
        entry_nome.delete(0, tk.END)
        entry_categoria.delete(0, tk.END)
        entry_preco.delete(0, tk.END)
        entry_quantidade.delete(0, tk.END)
        entry_marca.delete(0, tk.END)
        tabela.selection_remove(tabela.selection())

    def atualizar_tabela():
        for item in tabela.get_children():
            tabela.delete(item)
        for p in banco.listar_produtos():
            preco_fmt = f"{float(p.preco):.2f}"
            tabela.insert("", tk.END, values=(p.id, p.nome, p.categoria, preco_fmt, p.quantidade, p.marca))

    def ler_dados_produto():
        nome = entry_nome.get().strip()
        categoria = entry_categoria.get().strip()
        preco_txt = entry_preco.get().strip().replace(",", ".")
        qtd_txt = entry_quantidade.get().strip()
        marca = entry_marca.get().strip()

        if not nome or not preco_txt or not qtd_txt:
            messagebox.showwarning("Atenção", "Preencha Nome, Preço e Quantidade.", parent=janela)
            return None

        try:
            preco = float(preco_txt)
            quantidade = int(qtd_txt)
        except ValueError:
            messagebox.showerror("Erro", "Preço deve ser número (ex: 39.90) e Quantidade deve ser inteiro.", parent=janela)
            return None

        return Produto(nome, categoria, preco, quantidade, marca, id=id_selecionado[0])

    def cadastrar():
        produto = ler_dados_produto()
        if produto is None:
            return
        banco.cadastrar_produto(produto)
        messagebox.showinfo("Sucesso", "Produto cadastrado com sucesso!", parent=janela)
        limpar_campos()
        atualizar_tabela()
        ao_fechar()

    def atualizar():
        if id_selecionado[0] is None:
            messagebox.showwarning("Atenção", "Selecione um produto na lista para atualizar.", parent=janela)
            return
        produto = ler_dados_produto()
        if produto is None:
            return
        banco.atualizar_produto(produto)
        messagebox.showinfo("Sucesso", "Produto atualizado com sucesso!", parent=janela)
        limpar_campos()
        atualizar_tabela()
        ao_fechar()

    def excluir():
        if id_selecionado[0] is None:
            messagebox.showwarning("Atenção", "Selecione um produto na lista para excluir.", parent=janela)
            return
        if messagebox.askyesno("Confirmar", "Deseja realmente excluir este produto?", parent=janela):
            banco.excluir_produto(id_selecionado[0])
            messagebox.showinfo("Sucesso", "Produto excluído com sucesso!", parent=janela)
            limpar_campos()
            atualizar_tabela()
            ao_fechar()

    def selecionar_linha(event):
        selecao = tabela.selection()
        if not selecao:
            return
        valores = tabela.item(selecao[0], "values")
        id_selecionado[0] = int(valores[0])

        entry_nome.delete(0, tk.END)
        entry_nome.insert(0, valores[1])
        entry_categoria.delete(0, tk.END)
        entry_categoria.insert(0, valores[2])
        entry_preco.delete(0, tk.END)
        entry_preco.insert(0, valores[3])
        entry_quantidade.delete(0, tk.END)
        entry_quantidade.insert(0, valores[4])
        entry_marca.delete(0, tk.END)
        entry_marca.insert(0, valores[5])

    frame_botoes = tk.Frame(janela, bg=COR_FUNDO)
    frame_botoes.pack(pady=5)

    tk.Button(frame_botoes, text="Cadastrar", width=12, bg=COR_VERDE, fg="white", command=cadastrar).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Atualizar", width=12, bg=COR_LARANJA, fg="white", command=atualizar).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Excluir", width=12, bg=COR_VERMELHO, fg="white", command=excluir).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Limpar", width=12, bg=COR_CINZA, fg="white", command=limpar_campos).pack(side="left", padx=5)

    frame_tabela = tk.Frame(janela, bg=COR_FUNDO)
    frame_tabela.pack(fill="both", expand=True, padx=15, pady=10)

    colunas = ("id", "nome", "categoria", "preco", "quantidade", "marca")
    tabela = ttk.Treeview(frame_tabela, columns=colunas, show="headings")
    tabela.heading("id", text="ID")
    tabela.heading("nome", text="Nome")
    tabela.heading("categoria", text="Categoria")
    tabela.heading("preco", text="Preço (R$)")
    tabela.heading("quantidade", text="Qtd")
    tabela.heading("marca", text="Marca")

    tabela.column("id", width=40, anchor="center")
    tabela.column("nome", width=180)
    tabela.column("categoria", width=140)
    tabela.column("preco", width=100, anchor="e")
    tabela.column("quantidade", width=70, anchor="center")
    tabela.column("marca", width=150)

    scroll = ttk.Scrollbar(frame_tabela, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=scroll.set)
    tabela.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")

    tabela.bind("<<TreeviewSelect>>", selecionar_linha)
    atualizar_tabela()


# ============================================================
# TELA DE SERVIÇOS
# ============================================================
def abrir_tela_servicos(janela_pai, ao_fechar):
    janela = tk.Toplevel(janela_pai)
    janela.title("PetLove - Serviços")
    janela.configure(bg=COR_FUNDO)
    maximizar_janela(janela)

    id_selecionado = [None]

    frame_form = tk.LabelFrame(janela, text="Dados do Serviço", bg=COR_FUNDO, padx=10, pady=10)
    frame_form.pack(fill="x", padx=15, pady=10)

    tk.Label(frame_form, text="Nome:", bg=COR_FUNDO).grid(row=0, column=0, sticky="w", pady=4)
    entry_nome = tk.Entry(frame_form, width=30)
    entry_nome.grid(row=0, column=1, padx=5, pady=4)

    tk.Label(frame_form, text="Categoria:", bg=COR_FUNDO).grid(row=0, column=2, sticky="w", pady=4)
    entry_categoria = tk.Entry(frame_form, width=25)
    entry_categoria.grid(row=0, column=3, padx=5, pady=4)

    tk.Label(frame_form, text="Preço (R$):", bg=COR_FUNDO).grid(row=1, column=0, sticky="w", pady=4)
    entry_preco = tk.Entry(frame_form, width=30)
    entry_preco.grid(row=1, column=1, padx=5, pady=4)

    tk.Label(frame_form, text="Duração:", bg=COR_FUNDO).grid(row=1, column=2, sticky="w", pady=4)
    entry_duracao = tk.Entry(frame_form, width=25)
    entry_duracao.grid(row=1, column=3, padx=5, pady=4)

    tk.Label(frame_form, text="Descrição:", bg=COR_FUNDO).grid(row=2, column=0, sticky="w", pady=4)
    entry_descricao = tk.Entry(frame_form, width=68)
    entry_descricao.grid(row=2, column=1, columnspan=3, sticky="w", padx=5, pady=4)

    def limpar_campos():
        id_selecionado[0] = None
        entry_nome.delete(0, tk.END)
        entry_descricao.delete(0, tk.END)
        entry_preco.delete(0, tk.END)
        entry_duracao.delete(0, tk.END)
        entry_categoria.delete(0, tk.END)
        tabela.selection_remove(tabela.selection())

    def atualizar_tabela():
        for item in tabela.get_children():
            tabela.delete(item)
        for s in banco.listar_servicos():
            preco_fmt = f"{float(s.preco):.2f}"
            tabela.insert("", tk.END, values=(s.id, s.nome, s.descricao, preco_fmt, s.duracao, s.categoria))

    def ler_dados_servico():
        nome = entry_nome.get().strip()
        descricao = entry_descricao.get().strip()
        preco_txt = entry_preco.get().strip().replace(",", ".")
        duracao = entry_duracao.get().strip()
        categoria = entry_categoria.get().strip()

        if not nome or not preco_txt:
            messagebox.showwarning("Atenção", "Preencha pelo menos Nome e Preço.", parent=janela)
            return None

        try:
            preco = float(preco_txt)
        except ValueError:
            messagebox.showerror("Erro", "Preço inválido. Digite um número (ex: 60.00).", parent=janela)
            return None

        return Servico(nome, descricao, preco, duracao, categoria, id=id_selecionado[0])

    def cadastrar():
        servico = ler_dados_servico()
        if servico is None:
            return
        banco.cadastrar_servico(servico)
        messagebox.showinfo("Sucesso", "Serviço cadastrado com sucesso!", parent=janela)
        limpar_campos()
        atualizar_tabela()
        ao_fechar()

    def atualizar():
        if id_selecionado[0] is None:
            messagebox.showwarning("Atenção", "Selecione um serviço na lista para atualizar.", parent=janela)
            return
        servico = ler_dados_servico()
        if servico is None:
            return
        banco.atualizar_servico(servico)
        messagebox.showinfo("Sucesso", "Serviço atualizado com sucesso!", parent=janela)
        limpar_campos()
        atualizar_tabela()
        ao_fechar()

    def excluir():
        if id_selecionado[0] is None:
            messagebox.showwarning("Atenção", "Selecione um serviço na lista para excluir.", parent=janela)
            return
        if messagebox.askyesno("Confirmar", "Deseja realmente excluir este serviço?", parent=janela):
            banco.excluir_servico(id_selecionado[0])
            messagebox.showinfo("Sucesso", "Serviço excluído com sucesso!", parent=janela)
            limpar_campos()
            atualizar_tabela()
            ao_fechar()

    def selecionar_linha(event):
        selecao = tabela.selection()
        if not selecao:
            return
        valores = tabela.item(selecao[0], "values")
        id_selecionado[0] = int(valores[0])

        entry_nome.delete(0, tk.END)
        entry_nome.insert(0, valores[1])
        entry_descricao.delete(0, tk.END)
        entry_descricao.insert(0, valores[2])
        entry_preco.delete(0, tk.END)
        entry_preco.insert(0, valores[3])
        entry_duracao.delete(0, tk.END)
        entry_duracao.insert(0, valores[4])
        entry_categoria.delete(0, tk.END)
        entry_categoria.insert(0, valores[5])

    frame_botoes = tk.Frame(janela, bg=COR_FUNDO)
    frame_botoes.pack(pady=5)

    tk.Button(frame_botoes, text="Cadastrar", width=12, bg=COR_VERDE, fg="white", command=cadastrar).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Atualizar", width=12, bg=COR_LARANJA, fg="white", command=atualizar).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Excluir", width=12, bg=COR_VERMELHO, fg="white", command=excluir).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Limpar", width=12, bg=COR_CINZA, fg="white", command=limpar_campos).pack(side="left", padx=5)

    frame_tabela = tk.Frame(janela, bg=COR_FUNDO)
    frame_tabela.pack(fill="both", expand=True, padx=15, pady=10)

    colunas = ("id", "nome", "descricao", "preco", "duracao", "categoria")
    tabela = ttk.Treeview(frame_tabela, columns=colunas, show="headings")
    tabela.heading("id", text="ID")
    tabela.heading("nome", text="Nome")
    tabela.heading("descricao", text="Descrição")
    tabela.heading("preco", text="Preço (R$)")
    tabela.heading("duracao", text="Duração")
    tabela.heading("categoria", text="Categoria")

    tabela.column("id", width=40, anchor="center")
    tabela.column("nome", width=140)
    tabela.column("descricao", width=220)
    tabela.column("preco", width=90, anchor="e")
    tabela.column("duracao", width=90, anchor="center")
    tabela.column("categoria", width=120)

    scroll = ttk.Scrollbar(frame_tabela, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=scroll.set)
    tabela.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")

    tabela.bind("<<TreeviewSelect>>", selecionar_linha)
    atualizar_tabela()


# ============================================================
# TELA DE AGENDAMENTOS
# ============================================================
def abrir_tela_agendamentos(janela_pai, ao_fechar):
    janela = tk.Toplevel(janela_pai)
    janela.title("PetLove - Agendamentos")
    janela.configure(bg=COR_FUNDO)
    maximizar_janela(janela)

    id_selecionado = [None]
    mapa_pets = {}

    frame_form = tk.LabelFrame(janela, text="Dados do Agendamento", bg=COR_FUNDO, padx=10, pady=10)
    frame_form.pack(fill="x", padx=15, pady=10)

    tk.Label(frame_form, text="Pet (Dono):", bg=COR_FUNDO).grid(row=0, column=0, sticky="w", pady=4)
    combo_pet = ttk.Combobox(frame_form, width=35, state="readonly")
    combo_pet.grid(row=0, column=1, padx=5, pady=4)

    tk.Label(frame_form, text="Serviço:", bg=COR_FUNDO).grid(row=0, column=2, sticky="w", pady=4)
    combo_servico = ttk.Combobox(frame_form, width=25, state="readonly")
    combo_servico.grid(row=0, column=3, padx=5, pady=4)

    tk.Label(frame_form, text="Data (dd/mm/aaaa):", bg=COR_FUNDO).grid(row=1, column=0, sticky="w", pady=4)
    entry_data = tk.Entry(frame_form, width=38)
    entry_data.grid(row=1, column=1, padx=5, pady=4)

    tk.Label(frame_form, text="Horário (hh:mm):", bg=COR_FUNDO).grid(row=1, column=2, sticky="w", pady=4)
    entry_horario = tk.Entry(frame_form, width=28)
    entry_horario.grid(row=1, column=3, padx=5, pady=4)

    def carregar_opcoes():
        mapa_pets.clear()
        opcoes_pets = []
        for p in banco.listar_pets():
            texto = f"{p.nome} (CPF: {p.cpf_dono})"
            opcoes_pets.append(texto)
            mapa_pets[texto] = (p.nome, p.cpf_dono)
        combo_pet["values"] = opcoes_pets

        opcoes_servicos = [s.nome for s in banco.listar_servicos()]
        combo_servico["values"] = opcoes_servicos

    def limpar_campos():
        id_selecionado[0] = None
        combo_pet.set("")
        combo_servico.set("")
        entry_data.delete(0, tk.END)
        entry_horario.delete(0, tk.END)
        tabela.selection_remove(tabela.selection())

    def atualizar_tabela():
        for item in tabela.get_children():
            tabela.delete(item)
        for a in banco.listar_agendamentos():
            tabela.insert("", tk.END, values=(a.id, a.nome_pet, a.cpf_dono, a.nome_servico, a.data, a.horario))

    def ler_dados_agendamento():
        pet_escolhido = combo_pet.get()
        servico_escolhido = combo_servico.get().strip()
        data = entry_data.get().strip()
        horario = entry_horario.get().strip()

        if not pet_escolhido or not servico_escolhido or not data or not horario:
            messagebox.showwarning("Atenção", "Preencha todos os campos do agendamento.", parent=janela)
            return None

        if pet_escolhido not in mapa_pets:
            messagebox.showerror("Erro", "Selecione um pet válido.", parent=janela)
            return None

        nome_pet, cpf_dono = mapa_pets[pet_escolhido]
        return Agendamento(nome_pet, cpf_dono, servico_escolhido, data, horario, id=id_selecionado[0])

    def cadastrar():
        agendamento = ler_dados_agendamento()
        if agendamento is None:
            return
        banco.cadastrar_agendamento(agendamento)
        messagebox.showinfo("Sucesso", "Agendamento cadastrado com sucesso!", parent=janela)
        limpar_campos()
        atualizar_tabela()
        ao_fechar()

    def atualizar():
        if id_selecionado[0] is None:
            messagebox.showwarning("Atenção", "Selecione um agendamento na lista para atualizar.", parent=janela)
            return
        agendamento = ler_dados_agendamento()
        if agendamento is None:
            return
        banco.atualizar_agendamento(agendamento)
        messagebox.showinfo("Sucesso", "Agendamento atualizado com sucesso!", parent=janela)
        limpar_campos()
        atualizar_tabela()
        ao_fechar()

    def excluir():
        if id_selecionado[0] is None:
            messagebox.showwarning("Atenção", "Selecione um agendamento na lista para cancelar.", parent=janela)
            return
        if messagebox.askyesno("Confirmar", "Deseja realmente cancelar este agendamento?", parent=janela):
            banco.excluir_agendamento(id_selecionado[0])
            messagebox.showinfo("Sucesso", "Agendamento cancelado com sucesso!", parent=janela)
            limpar_campos()
            atualizar_tabela()
            ao_fechar()

    def selecionar_linha(event):
        selecao = tabela.selection()
        if not selecao:
            return
        valores = tabela.item(selecao[0], "values")
        id_selecionado[0] = int(valores[0])

        texto_pet = f"{valores[1]} (CPF: {valores[2]})"
        combo_pet.set(texto_pet)
        combo_servico.set(valores[3])

        entry_data.delete(0, tk.END)
        entry_data.insert(0, valores[4])
        entry_horario.delete(0, tk.END)
        entry_horario.insert(0, valores[5])

    frame_botoes = tk.Frame(janela, bg=COR_FUNDO)
    frame_botoes.pack(pady=5)

    tk.Button(frame_botoes, text="Agendar", width=12, bg=COR_VERDE, fg="white", command=cadastrar).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Atualizar", width=12, bg=COR_LARANJA, fg="white", command=atualizar).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Cancelar", width=12, bg=COR_VERMELHO, fg="white", command=excluir).pack(side="left", padx=5)
    tk.Button(frame_botoes, text="Limpar", width=12, bg=COR_CINZA, fg="white", command=limpar_campos).pack(side="left", padx=5)

    frame_tabela = tk.Frame(janela, bg=COR_FUNDO)
    frame_tabela.pack(fill="both", expand=True, padx=15, pady=10)

    colunas = ("id", "nome_pet", "cpf_dono", "nome_servico", "data", "horario")
    tabela = ttk.Treeview(frame_tabela, columns=colunas, show="headings")
    tabela.heading("id", text="ID")
    tabela.heading("nome_pet", text="Pet")
    tabela.heading("cpf_dono", text="CPF do Dono")
    tabela.heading("nome_servico", text="Serviço")
    tabela.heading("data", text="Data")
    tabela.heading("horario", text="Horário")

    tabela.column("id", width=40, anchor="center")
    tabela.column("nome_pet", width=140)
    tabela.column("cpf_dono", width=130)
    tabela.column("nome_servico", width=170)
    tabela.column("data", width=100, anchor="center")
    tabela.column("horario", width=90, anchor="center")

    scroll = ttk.Scrollbar(frame_tabela, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=scroll.set)
    tabela.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")

    tabela.bind("<<TreeviewSelect>>", selecionar_linha)
    carregar_opcoes()
    atualizar_tabela()


# ============================================================
# TELA PRINCIPAL
# ============================================================
def iniciar_sistema():
    banco.criar_tabelas()

    root = tk.Tk()
    root.title("PetLove - Sistema de Gerenciamento de Pet Shop")
    root.configure(bg=COR_FUNDO)
    maximizar_janela(root)

    # Cabeçalho
    topo = tk.Frame(root, bg=COR_TOPO, height=110)
    topo.pack(fill="x")

    tk.Label(
        topo,
        text="PetLove",
        font=("Arial", 28, "bold"),
        bg=COR_TOPO,
        fg="white",
    ).pack(pady=(18, 0))

    tk.Label(
        topo,
        text="Sistema de Gerenciamento de Pet Shop",
        font=("Arial", 12),
        bg=COR_TOPO,
        fg="#e2e8f0",
    ).pack(pady=(0, 18))

    # Área central (fica bem alinhada em tela cheia)
    area_central = tk.Frame(root, bg=COR_FUNDO)
    area_central.pack(expand=True)

    # Resumo de cadastros no SQLite
    label_resumo = tk.Label(area_central, text="", font=("Arial", 12), bg=COR_FUNDO, fg="#2d3748")
    label_resumo.pack(pady=(0, 18))

    def atualizar_resumo():
        qtd_clientes = len(banco.listar_clientes())
        qtd_pets = len(banco.listar_pets())
        qtd_produtos = len(banco.listar_produtos())
        qtd_servicos = len(banco.listar_servicos())
        qtd_agend = len(banco.listar_agendamentos())
        label_resumo.config(
            text=(
                f"Clientes: {qtd_clientes}  |  Pets: {qtd_pets}  |  Produtos: {qtd_produtos}\n"
                f"Serviços: {qtd_servicos}  |  Agendamentos: {qtd_agend}"
            )
        )

    def exportar_csv():
        banco.exportar_tudo_para_csv()
        messagebox.showinfo(
            "Exportação concluída",
            "Os dados do banco SQLite foram exportados para a pasta 'PetLove/dados' em formato CSV!",
        )

    # Menu de botões
    frame_menu = tk.Frame(area_central, bg=COR_FUNDO)
    frame_menu.pack(pady=5)

    botoes = [
        ("Gerenciar Clientes", lambda: abrir_tela_clientes(root, atualizar_resumo), COR_BOTAO),
        ("Gerenciar Pets", lambda: abrir_tela_pets(root, atualizar_resumo), COR_BOTAO),
        ("Gerenciar Produtos", lambda: abrir_tela_produtos(root, atualizar_resumo), COR_BOTAO),
        ("Gerenciar Serviços", lambda: abrir_tela_servicos(root, atualizar_resumo), COR_BOTAO),
        ("Gerenciar Agendamentos", lambda: abrir_tela_agendamentos(root, atualizar_resumo), COR_BOTAO),
        ("Exportar Backup (CSV)", exportar_csv, COR_VERDE),
        ("Sair", root.destroy, COR_VERMELHO),
    ]

    for texto, comando, cor in botoes:
        tk.Button(
            frame_menu,
            text=texto,
            width=34,
            height=2,
            bg=cor,
            fg="white",
            font=("Arial", 11, "bold"),
            cursor="hand2",
            command=comando,
        ).pack(pady=6)

    atualizar_resumo()
    root.deiconify()
    root.lift()
    root.focus_force()
    root.mainloop()


if __name__ == "__main__":
    iniciar_sistema()
