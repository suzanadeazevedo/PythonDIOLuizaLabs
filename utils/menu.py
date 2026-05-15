import textwrap

class Menu:
    def __init__(self):
        self.menu = """\n
        ================ MENU ================
        [d]\tDepositar
        [s]\tSacar
        [e]\tExtrato
        [nc]\tNova conta
        [lc]\tListar contas
        [nu]\tNovo usuário
        [q]\tSair
        => """

    def mostrar(self):
        return input(textwrap.dedent(self.menu))