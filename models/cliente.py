class Cliente:
    def __init__(self, endereco, lista_de_contas=None):
        self._endereco = endereco
        self.lista_de_contas = lista_de_contas or []

    def adicionar_conta(self, conta):
        self.lista_de_contas.append(conta)

    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)