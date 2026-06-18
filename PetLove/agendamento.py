class Agendamento:
    def __init__(self, pet, servico, data, horario, status):
        self.pet = pet
        self.servico = servico
        self.data = data
        self.horario = horario
        self.status = status

    def exibirDados(self):
        print("\n=== DADOS DO AGENDAMENTO ===")
        print(f"Pet: {self.pet}")
        print(f"Serviço: {self.servico}")
        print(f"Data: {self.data}")
        print(f"Horário: {self.horario}")
        print(f"Status: {self.status}")
    
    def atualizarPet(self, novo_pet):
        self.pet = novo_pet

    def atualizarServico(self, novo_servico):
        self.servico = novo_servico

    def atualizarData(self, nova_data):
        self.data = nova_data
    
    def atualizarHorario(self, novo_horario):
        self.horario = novo_horario

    def atualizarStatus(self, novo_status):
        self.status = novo_status
