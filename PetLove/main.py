from cliente import Cliente
from pet import Pet
from produto import Produto
from agendamento import Agendamento
from servico import Servico
from petshop import Petshop
from rich import print

petshop = Petshop("PetLove")

while True:

    print("[yellow]=[/]" * 30)
    print("          PET SHOP")
    print("[yellow]=[/]" * 30)

    print("1 - Clientes")
    print("2 - Pets")
    print("3 - Produtos")
    print("4 - Serviços")
    print("5 - Agendamentos")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":

        while True:
            
            print("[yellow]=[/]" * 30)
            print("        MENU CLIENTE")
            print("[yellow]=[/]" * 30)
            print("1 - Cadastrar Cliente")
            print("2 - Listar Clientes")
            print("3 - Atualizar Cliente")
            print("0 - Voltar")

            opcao_cliente = input("Escolha uma opção: ")

            if opcao_cliente == "1":
                
                nome = input("Nome: ")
                cpf = input("Cpf: ")
                telefone = input("Telefone: ")
                email = input("Email: ")
                endereco = input("Endereço: ")

                cliente = Cliente(
                    nome,
                    cpf,
                    telefone,
                    email,
                    endereco
                )

                petshop.adicionarCliente(cliente)
                print("Cliente cadastrado com sucesso.")

            elif opcao_cliente == "2":

                if len(petshop.clientes) == 0:
                    print("Nenhum cliente cadastrado.")

                else:
                    for cliente in petshop.clientes:
                        cliente.exibirDados()

            elif opcao_cliente == "3":

                cpf_busca = input("Digite o CPF do cliente: ")

                encontrado = False

                for cliente in petshop.clientes:
                    if cliente.cpf == cpf_busca:
    
                        print("\nCliente encontrado!")

                        novo_nome = input("Novo nome: ")
                        novo_cpf = input("Novo CPF: ")
                        novo_telefone = input("Novo telefone: ")
                        novo_email = input("Novo email: ")
                        novo_endereco = input("Novo endereço: ")

                        cliente.atualizarNome(novo_nome)
                        cliente.atualizarCpf(novo_cpf)
                        cliente.atualizarTelefone(novo_telefone)
                        cliente.atualizarEmail(novo_email)
                        cliente.atualizarEndereco(novo_endereco)

                        print("Cliente atualizado com sucesso!")

                        encontrado = True
                        break

                if not encontrado:
                    print("Cliente não encontrado.")
    elif opcao == "0":
        break

    