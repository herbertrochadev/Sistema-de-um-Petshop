class Cliente:
    def __init__(self, nome, cpf, telefone, email, endereco, id=None):
        self.id = id
        self.nome = nome
        self.cpf = cpf
        self.telefone = telefone
        self.email = email
        self.endereco = endereco

    def exibirDados(self):
        print("\n=== DADOS DO CLIENTE ===")
        print(f"Nome: {self.nome}")
        print(f"CPF: {self.cpf}")
        print(f"Telefone: {self.telefone}")
        print(f"Email: {self.email}")
        print(f"Endereço: {self.endereco}")

    def atualizarNome(self, novo_nome):
        self.nome = novo_nome
    
    def atualizarCpf(self, novo_cpf):
        self.cpf = novo_cpf
    
    def atualizarTelefone(self, novo_telefone):
        self.telefone = novo_telefone

    def atualizarEmail(self, novo_email):
        self.email = novo_email

    def atualizarEndereco(self, novo_endereco):
        self.endereco = novo_endereco
        