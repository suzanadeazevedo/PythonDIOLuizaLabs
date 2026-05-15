from models.historico import Historico

class Conta:
    def __init__(self, numero, cliente, agencia="0010", saldo=0):
        self._agencia = agencia
        self._numero = numero
        self._cliente = cliente
        self._historico = Historico()
        self._saldo = saldo

    @classmethod
    def nova_conta(cls, cliente, numero):
        return cls(numero, cliente)

    @property
    def saldo(self):
        return self._saldo

    @property
    def numero(self):
        return self._numero

    @property
    def agencia(self):
        return self._agencia

    @property
    def cliente(self):
        return self._cliente

    @property
    def historico(self):
        return self._historico

    def sacar(self, valor):
        if valor > self._saldo:
            print("Saldo insuficiente - Operação CANCELADA")
            return False
        elif valor > 0:
            self._saldo -= valor
            print("Saque realizado com sucesso")
            return True
        else:
            print("Operação FALHOU! O valor informado é inválido")
            return False

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print("Depósito realizado com sucesso")
            return True
        else:
            print("Operação FALHOU! O valor informado é inválido")
            return False
