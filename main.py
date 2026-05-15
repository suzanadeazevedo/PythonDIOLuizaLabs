from models.cliente import Cliente
from models.conta_corrente import ContaCorrente
from models.deposito import Deposito
from models.pessoa_fisica import PessoaFisica
from models.saque import Saque
from utils.menu import Menu


clientes = []
contas = []


def filtrar_cliente(cpf, clientes):
    clientes_filtrados = [cliente for cliente in clientes if cliente.cpf == cpf]
    return clientes_filtrados[0] if clientes_filtrados else None


def recuperar_conta_cliente(cliente):
    if not cliente.lista_de_contas:
        return None
    return cliente.lista_de_contas[0]


def criar_cliente(clientes):
    cpf = input("Informe o CPF (somente números): ")
    cliente = filtrar_cliente(cpf, clientes)

    if cliente:
        print("Já existe cliente com esse CPF.")
        return

    nome = input("Informe o nome completo: ")
    data_nasc = input("Informe a data de nascimento (dd/mm/aaaa): ")
    endereco = input("Informe o endereço: ")

    cliente = PessoaFisica(cpf=cpf, nome=nome, data_nasc=data_nasc, endereco=endereco)
    clientes.append(cliente)

    print("Cliente criado com sucesso!")


def criar_conta(numero_conta, clientes, contas):
    cpf = input("Informe o CPF do cliente: ")
    cliente = filtrar_cliente(cpf, clientes)

    if not cliente:
        print("Cliente não encontrado.")
        return

    conta = ContaCorrente(numero=numero_conta, cliente=cliente)
    contas.append(conta)
    cliente.adicionar_conta(conta)

    print("Conta criada com sucesso!")


def listar_contas(contas):
    if not contas:
        print("Não existem contas cadastradas.")
        return

    for conta in contas:
        print("=" * 100)
        print(conta)


def depositar(clientes, contas):
    cpf = input("Informe o CPF do cliente: ")
    cliente = filtrar_cliente(cpf, clientes)

    if not cliente:
        print("Cliente não encontrado.")
        return

    conta = recuperar_conta_cliente(cliente)
    if not conta:
        print("Cliente sem conta cadastrada.")
        return

    valor = float(input("Informe o valor do depósito: "))
    transacao = Deposito(valor)
    transacao.registrar(conta)


def sacar(clientes):
    cpf = input("Informe o CPF do cliente: ")
    cliente = filtrar_cliente(cpf, clientes)

    if not cliente:
        print("Cliente não encontrado.")
        return

    conta = recuperar_conta_cliente(cliente)
    if not conta:
        print("Cliente sem conta cadastrada.")
        return

    valor = float(input("Informe o valor do saque: "))
    transacao = Saque(valor)
    transacao.registrar(conta)


def exibir_extrato(clientes):
    cpf = input("Informe o CPF do cliente: ")
    cliente = filtrar_cliente(cpf, clientes)

    if not cliente:
        print("Cliente não encontrado.")
        return

    conta = recuperar_conta_cliente(cliente)
    if not conta:
        print("Cliente sem conta cadastrada.")
        return

    print("\n================ EXTRATO ================")
    print(f"Saldo: R$ {conta.saldo:.2f}")
    print("Transações:")
    if conta.historico.transacoes:
        for transacao in conta.historico.transacoes:
            print(transacao)
    else:
        print("Nenhuma transação realizada.")


def main():
    menu = Menu()

    while True:
        opcao = menu.mostrar()

        if opcao == "d":
            depositar(clientes, contas)

        elif opcao == "s":
            sacar(clientes)

        elif opcao == "e":
            exibir_extrato(clientes)

        elif opcao == "nu":
            criar_cliente(clientes)

        elif opcao == "nc":
            numero_conta = len(contas) + 1
            criar_conta(numero_conta, clientes, contas)

        elif opcao == "lc":
            listar_contas(contas)

        elif opcao == "q":
            break

        else:
            print("\n@@@ Operação inválida, por favor selecione novamente a operação desejada. @@@")


if __name__ == "__main__":
    main()