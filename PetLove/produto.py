class Produto:
    def __init__(self, nome, categoria, preco, quantidade, marca, id=None):
        self.id = id
        self.nome = nome
        self.categoria = categoria
        self.preco = preco
        self.quantidade = quantidade
        self.marca = marca

    def exibirDados(self):
        print("\n=== DADOS DO PRODUTO ===")
        print(f"Nome: {self.nome}")
        print(f"Categoria: {self.categoria}")
        print(f"Preço: {self.preco}")
        print(f"Quantidade: {self.quantidade}")
        print(f"Marca: {self.marca}")

    def atualizarNome(self, novo_nome):
        self.nome = novo_nome

    def atualizarCategoria(self, nova_categoria):
        self.categoria = nova_categoria

    def atualizarPreco(self, novo_preco):
        self.preco = novo_preco

    def atualizarQuantidade(self, nova_quantidade):
        self.quantidade = nova_quantidade

    def atualizarMarca(self, nova_marca):
        self.marca = nova_marca