from models.cliente import Cliente

class PessoaFisica(Cliente):
    def __init__(self, cpf, nome, data_nasc, endereco, lista_de_contas=None):
        self._cpf = cpf
        self._nome = nome
        self._data_nasc = data_nasc
        super().__init__(endereco, lista_de_contas)

    @property
    def cpf(self):
        return self._cpf

    @property
    def nome(self):
        return self._nome

    @property
    def data_nasc(self):
        return self._data_nasc