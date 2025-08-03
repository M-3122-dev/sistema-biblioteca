from classe_livros import Livro  # importante importar aqui para acessar o contador

class SistemaBiblioteca:
    @classmethod
    def mostrar_total_livros(cls):
        print(f"Total de livros cadastrados: {Livro.contador_livros}")

    @staticmethod
    def validar_cpf(cpf):
        cpf = cpf.replace(".", "").replace("-", "")
        if len(cpf) == 11 and cpf.isdigit():
            print("CPF válido.")
            return True
        else:
            print("CPF inválido. Deve conter exatamente 11 dígitos numéricos.")
            return False
