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

    if opcao == "1": # MENU CLIENTE

        while True:
            
            print("[yellow]=[/]" * 30)
            print("        MENU CLIENTE")
            print("[yellow]=[/]" * 30)
            print("1 - Cadastrar Cliente")
            print("2 - Listar Clientes")
            print("3 - Atualizar Cliente")
            print("4 - Excluir Cliente")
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

            elif opcao_cliente == "4":

                cpf_busca = input("Digite o CPF do cliente que deseja excluir: ")
                
                encontrado = False
                
                for cliente in petshop.clientes:

                    if cliente.cpf == cpf_busca:
                        petshop.clientes.remove(cliente)
                        print("Cliente excluído.")

                if not encontrado:
                    print("Cliente não encontrado.")

            elif opcao_cliente == "0":
                 break
            
            else:
                print("Opção inválida.")
    
    elif opcao == "2": # MENU PETS

        while True:

            print("[yellow]=[/]" * 30)
            print("        MENU DO PET")
            print("[yellow]=[/]" * 30)
            print("1 - Cadastrar Pet")
            print("2 - Listar Pets")
            print("3 - Atualizar Pet")
            print("4 - Excluir Pet")
            print("0 - Voltar")

            opcao_pet = input("Escolha uma opcção: ")

            if opcao_pet == "1":

                nome = input("Nome: ")
                especie = input("Especie: ")
                raca = input("Raça: ")
                idade = input("Idade: ")
                cpf_dono = input("CPF do dono: ")

                encontrado = False

                for cliente in petshop.clientes:
                    if cliente.cpf == cpf_dono:
                        encontrado = True
                        break

                if encontrado:
                    pet = Pet(
                        nome,
                        especie,
                        raca,
                        idade,
                        cpf_dono
                    )

                    petshop.adicionarPet(pet)
                    print("Pet cadastrado com sucesso!")

                else:
                    print("Cliente não encontrado. Cadastre o cliente primeiro.")
            
            elif opcao_pet == "2":

                if len(petshop.pets) == 0:
                    print("Nenhum pet cadastrado.")

                else:
                    for pet in petshop.pets:
                        pet.exibirDados()

            elif opcao_pet == "3":

                cpf_busca = input("Digite o CPF do cliente: ")

                encontrado = False

                for cliente in petshop.clientes:
                    if cliente.cpf == cpf_busca:
    
                        print("\nCliente encontrado!")

                        novo_nome = input("Novo nome: ")
                        nova_especie = input("Nova especie: ")
                        nova_raca = input("Nova raça: ")
                        nova_idade = input("Nova idade: ")
                        novo_cpf_dono = input("Novo CPF do dono: ")

                        pet.atualizarNome(novo_nome)
                        pet.atualizarEspecie(nova_especie)
                        pet.atualizareRaca(nova_raca)
                        pet.atualizarIdade(nova_idade)
                        pet.atualizarDono(novo_cpf_dono)

                        print("Pet atualizado com sucesso!")

                        encontrado = True
                        break
            
            elif opcao_pet == "4":

                nome_busca = input("Digite o nome do pet que deseja exluir:")

                encontrado = False

                for pet in petshop.pets:

                    if pet.nome == nome_busca:
                        
                        petshop.pets.remove(pet)
                        print("Pet excluido.")

                if not encontrado:
                    print("Pet não encontrado.")
            
            elif opcao_pet == "0":
                break
                
            else:
                print("Opção inválida.")
    
    elif opcao == "3": # MENU PRODUTOS

        while True:

            print("[yellow]=[/]" * 30)
            print("        MENU DE PRODUTOS")
            print("[yellow]=[/]" * 30)
            print("1 - Cadastrar Produto")
            print("2 - Listar Produtos")
            print("3 - Atualizar Produtos")
            print("4 - Excluir Produto")
            print("0 - Voltar")

            opcao_produto = input("Escolha uma opção: ")

            if opcao_produto == "1":

                nome = input("Nome: ")
                categoria = input("Categoria: ")
                preco = input("Preço: ")
                quantidade = input("Quantidade: ")
                marca = input("Marca: ")

                produto = Produto(
                    nome,
                    categoria,
                    preco,
                    quantidade,
                    marca
                )

                petshop.adicionarProduto(produto)
                print("Produto cadastrado com sucesso.")

            elif opcao_produto == "2":

                if len(petshop.produtos) == 0:
                    print("Nenhum produto cadastrado.")

                else:
                    for produto in petshop.produtos:
                        produto.exibirDados()

            elif opcao_produto == "3":

                nome_busca = input("Digite o nome do produto que deseja atualizar:")

                encontrado = False

                for produto in petshop.produtos:
                    if produto.nome == nome_busca:
                        print("Produto encontrado!")

                        novo_nome = input("Novo nome:")
                        nova_categoria = input("Nova categoria: ")
                        novo_preco = float(input("Novo preço: "))
                        nova_quantidade = input("Nova quantidade: ")
                        nova_marca = input("Nova marca: ")

                        produto.atualizarNome(novo_nome)
                        produto.atualizarCategoria(nova_categoria)
                        produto.atualizarPreco(novo_preco)
                        produto.atualizarQuantidade(nova_quantidade)
                        produto.atualizarMarca(nova_marca)

                        print("Produto atualizado com sucesso!")

                        encontrado = True
                        break
                
                if not encontrado:
                    print("Produto não encontrado.")
            
            elif opcao_produto == "4":

                nome_busca = input("Digite o nome do produto que deseja excluir")

                encontrado = False

                for produto in petshop.produtos:

                    if produto.nome == nome_busca:

                        petshop.produtos.remove(produto)
                        print("Produto excluído!")

                        encontrado = True
                        break

                if not encontrado:
                    print("Produto não encontrado.")

            elif opcao_produto == "0":
                break

            else:
                print("Opção inválida.")
    
    elif opcao == "4": # MENU SERVIÇOS

        while True:

            print("[yellow]=[/]" * 30)
            print("       MENU DE SERVIÇOS")
            print("[yellow]=[/]" * 30)

            print("1 - Cadastrar Serviço")
            print("2 - Listar Serviços")
            print("3 - Atualizar Serviço")
            print("4 - Excluir Serviço")
            print("0 - Voltar")

            opcao_servico = input("Escolha uma opção: ")

            if opcao_servico == "1":

                nome = input("Nome: ")
                descricao = input("Descrição: ")
                preco = float(input("Preço: "))
                duracao = input("Duração: ")
                categoria = input("Categoria: ")

                servico = Servico(
                    nome,
                    descricao,
                    preco,
                    duracao,
                    categoria
                )

                petshop.adicionarServico(servico)
                print("Serviço cadastrado com sucesso.")

            elif opcao_servico == "2":

                if len(petshop.servicos) == 0:
                    print("Nenhum serviço cadastrado")

                else:
                    for servico in petshop.servicos:
                        servico.exibirDados()

            elif opcao_servico == "3":

                nome_busca = input("Digite o nome do serviço que deseja atualizar: ")

                encontrado = False

                for servico in petshop.servicos:
                    if servico.nome == nome_busca:
                        print("Serviço encontrado")


                        novo_nome = input("Novo nome: ")
                        nova_descricao = input("Nova descrição: ")
                        novo_preco = input("Novo preço: ")
                        nova_duracao = input("Nova duração: ")
                        nova_categoria = input("Nova categoria: ")

                        servico.atualizarNome(novo_nome)
                        servico.atualizarDescricao(nova_descricao)
                        servico.atualizarPreco(novo_preco)
                        servico.atualizarDuracao(nova_duracao)
                        servico.atualizarCategoria(nova_categoria)

                        print("Serviço atualizado com sucesso!")

                        encontrado = True
                        break
                    
                    if not encontrado:
                        print("Produto não encontrado.")

            elif opcao_servico == "4":

                nome_busca = input("Digite o nome do serviço que deseja excluir: ")


                encontrado = False

                for servico in petshop.servicos:

                    if servico.nome == nome_busca:
                        petshop.servicos.remove(servico)
                        print("Serviço excluido.")
                        encontrado = True
                        break

                    if not encontrado:
                        print("Produto não encontrado.")

            elif opcao_servico == "0":
                break

            else:
                print("Opção inválida.")

    elif opcao == "5":

        while True:

            print("[yellow]=[/]" * 30)
            print("       MENU AGENDAMENTOS")
            print("[yellow]=[/]" * 30)
            
            print("1 - Agendar Serviços")
            print("2 - Listar Agendamentos")
            print("3 - Atualizar Agendamento")
            print("4 - Cancelar Agendamento")
            print("0 - Voltar")

            opcao_agendamento = input("Escolha uma opção: ")

            if opcao_agendamento == "1":

                if len(petshop.clientes) == 0:
                    print("Nenhum cliente cadastrado.")
                    continue

                if len(petshop.pets) == 0:
                    print("Nenhum pet cadastrado.")
                    continue

                if len(petshop.servicos) == 0:
                    print("Nenhum serviço cadastrado.")
                    continue

                cpf_dono = input("CPF do dono: ")
                nome_pet = input("Nome do pet: ")

                print("\nServiços disponíveis:")

                for servico in petshop.servicos:
                    print(f"- {servico.nome}")

                nome_servico = input("\n Digite o nome do serviço: ")

                data = input("Data: ")
                horario = input("Horário: ")

                cliente_existe = False

                for cliente in petshop.clientes:

                    if cliente.cpf == cpf_dono:
                        cliente_existe = True
                        break

                    if not cliente_existe:
                        print("Cliente não encontrado.")
                        continue

                pet_existe = False

                for pet in petshop.pets:

                    if pet.nome == nome_pet and pet.cpf_dono == cpf_dono:
                        pet_existe = True
                        break

                    if not cliente_existe:
                        print("Pet não encontrado.")
                        continue

                servico_existe = False

                for servico in petshop.servicos:

                    if servico.nome == nome_servico:
                        servico_existe = True
                        break

                    if not servico_existe:
                        print("Serviço não encontrado.")
                        continue

                agendamento = Agendamento(
                    nome_pet,
                    cpf_dono,
                    nome_servico,
                    data,
                    horario
                )

                petshop.adicionarAgendamento(agendamento)
                print("Agendamento realizado com sucesso!")

            elif opcao_agendamento == "2":

                if len(petshop.agendamentos) == 0:
                    print("Nenhum agendamento cadastrado.")

                else:

                    for agendamento in petshop.agendamentos:
                        agendamento.exibirDados()

            elif opcao_agendamento == "3":

                cpf_busca = input("CPF do dono: ")
                nome_pet = input("Nome do pet: ")

                encontrado = False

                for agendamento in petshop.agendamentos:

                    if agendamento.cpf_dono == cpf_busca and agendamento.nome_pet == nome_pet:

                        print("\nAgendamento encontrado")
                        print("\nServiços disponíveis:")

                        for i, servico in enumerate(petshop.servicos, start=1):
                            print(f"{i} - {servico.nome}")

                        opcao_servico = int(input("Escolha o novo serviço: "))

                        novo_servico = petshop.servicos[opcao_servico - 1].nome

                        nova_data = input("Nova data: ")
                        novo_horario = input("Novo horário: ")

                        agendamento.atualizarServico(novo_servico)
                        agendamento.atualizarData(nova_data)
                        agendamento.atualizarHorario(novo_horario)

                        print("Agendamento atualizado com sucesso!")

                        encontrado = True
                        break

                    if not encontrado:
                        print("Agendamento não encontrado.")

            elif opcao_agendamento == "4":

                cpf_busca = input("CPF do dono: ")
                nome_pet = input("Nome do pet: ")

                encontrado = False

                for agendamento in petshop.agendamentos:

                     if agendamento.cpf_dono == cpf_busca and agendamento.nome_pet == nome_pet:

                        petshop.agendamentos.remove(agendamento)

                        print("Agendamento cancelado com sucesso!")

                        encontrado = True
                        break

                if not encontrado:
                    print("Agendamento não encontrado.")

            elif opcao_agendamento == "0":
                break

            else:
                print("Opção inválida.")

    elif opcao == "0":
        break

    else:
        print("Opcão inválida.")