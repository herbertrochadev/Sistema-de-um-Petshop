class Pet:
    def __init__(self, nome, especie, raca, idade, dono, id=None):
        self.id = id
        self.nome = nome
        self.especie = especie
        self.raca = raca
        self.idade = idade
        self.cpf_dono = dono

    def exibirDados(self):
        print("\n=== DADOS DO PET ===")
        print(f"Nome: {self.nome}")
        print(f"Especie: {self.especie}")
        print(f"Raça: {self.raca}")
        print(f"Idade: {self.idade}")
        print(f"CPF do dono: {self.cpf_dono}")
    
    def atualizarNome(self, novo_nome):
        self.nome = novo_nome

    def atualizarEspecie(self, nova_especie):
        self.especie = nova_especie

    def atualizarRaca(self, nova_raca):
        self.raca = nova_raca

    def atualizarIdade(self, nova_idade):
        self.idade = nova_idade

    def atualizarDono(self, novo_dono):
        self.cpf_dono = novo_dono