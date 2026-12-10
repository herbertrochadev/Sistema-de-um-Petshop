class Agendamento:
    def __init__(self, nome_pet, cpf_dono, nome_servico, data, horario, id=None):
        self.id = id
        self.nome_pet = nome_pet
        self.cpf_dono = cpf_dono
        self.nome_servico = nome_servico
        self.data = data
        self.horario = horario

    def exibirDados(self):
        print("\n=== DADOS DO AGENDAMENTO ===")
        print(f"Pet: {self.nome_pet}")
        print(f"CPF do dono: {self.cpf_dono}")
        print(f"Serviço: {self.nome_servico}")
        print(f"Data: {self.data}")
        print(f"Horário: {self.horario}")
    
    def atualizarServico(self, novo_servico):
        self.nome_servico = novo_servico

    def atualizarData(self, nova_data):
        self.data = nova_data
    
    def atualizarHorario(self, novo_horario):
        self.horario = novo_horario
