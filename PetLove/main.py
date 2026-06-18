from cliente import Cliente
from petshop import Petshop

petshop = Petshop("Pet feliz")

cliente1 = Cliente(
    "Herbert",
    "120.955.424.01",
    "(82) 9 8872-0941",
    "hwr1@aluno.ifal.edu.br",
    "Estrela de Alagoas"
)

petshop.adicionarCliente(cliente1)
petshop.exibirDados()