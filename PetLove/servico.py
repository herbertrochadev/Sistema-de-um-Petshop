class Servico:
    def __init__(self, nome, descricao, preco, duracao, categoria, id=None):
        self.id = id
        self.nome = nome
        self.descricao = descricao
        self.preco = preco
        self.duracao = duracao
        self.categoria = categoria

    def exibirDados(self):
        print("\n=== DADOS DO SERVIÇO ===")
        print(f"Nome: {self.nome}")
        print(f"Descrição: {self.descricao}")
        print(f"Preço: {self.preco}")
        print(f"Duração: {self.duracao}")
        print(f"Categoria: {self.categoria}")
    
    def atualizarNome(self, novo_nome):
        self.nome = novo_nome

    def atualizarDescricao(self, nova_descricao):
        self.descricao = nova_descricao

    def atualizarPreco(self, novo_preco):
        self.preco = novo_preco

    def atualizarDuracao(self, nova_duracao):
        self.duracao = nova_duracao

    def atualizarCategoria(self, nova_categoria):
        self.categoria = nova_categoria