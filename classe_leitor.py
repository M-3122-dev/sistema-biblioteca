from classe_pessoa import Pessoa

class Leitor(Pessoa):

    def __init__(self, nome, cpf, matricula):
        super().__init__(nome, cpf)
        self._matricula = matricula

    @property
    def matricula(self):
        return self._matricula
    
    @matricula.setter
    def matricula(self, novo_valor):
        if isinstance(novo_valor, int):
            self._matricula = novo_valor
            print("Matrícula válida")
        else:
            print("Matrícula inválida")
    
    def exibir_dados(self):
        return (f"Nome: {self.nome}\n"
                f"CPF: {self.cpf}\n"
                f"Matrícula: {self.matricula}")
