class Petshop:
    def __init__(self, nome):
        self.nome = nome
        self.clientes = []
        self.pets = []
        self.produtos = []
        self.servicos = []
        self.agendamentos = []

    def exibirDados(self):
        print("\n=== PET SHOP ===")
        print(f"Nome: {self.nome}")
        print(f"Clientes cadastrados: {len(self.clientes)}")
        print(f"Pets cadastrados: {len(self.pets)}")
        print(f"Produtos cadastrados: {len(self.produtos)}")
        print(f"Serviços cadastrados: {len(self.servicos)}")
        print(f"Agendamentos cadastrados: {len(self.agendamentos)}")

    def adicionarCliente(self, cliente):
        self.clientes.append(cliente)

    def adicionarPet(self, pet):
        self.pets.append(pet)

    def adicionarProduto(self, produto):
        self.produtos.append(produto)

    def adicionarServico(self, servico):
        self.servicos.append(servico)
        
    def adicionarAgendamento(self, agendamento):
        self.agendamentos.append(agendamento)
