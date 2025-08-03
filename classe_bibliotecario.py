from classe_pessoa import Pessoa

class Bibliotecario(Pessoa):

    def __init__(self, nome, cpf, salario_base=2000):
        super().__init__(nome, cpf)
        self._salario_base = salario_base

    @property
    def salario(self):
        return self._salario_base
    
    @salario.setter
    def salario(self, novo_salario):
        if novo_salario >= self._salario_base:
            self._salario_base = novo_salario
            print(f"Seu novo salário: {self._salario_base}")
        else:
            print("Salário inválido. O novo salário deve ser maior ou igual ao atual.")

    def exibir_dados(self):
        return (f"Nome: {self.nome}\n"
                f"CPF: {self.cpf}\n"
                f"Salário Base: {self.salario}")  # usando property
