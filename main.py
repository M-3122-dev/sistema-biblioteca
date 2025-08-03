from classe_sistema_bancario import SistemaBiblioteca
from classe_bibliotecario import Bibliotecario
from classe_leitor import Leitor
from funcoes_biblioteca import cadastrar_livro, realizar_emprestimo
from classe_livros import Livro


def main():
    print("===== SISTEMA BIBLIOTECA MÜCK =====")

    cpf_leitor = input("Qual é seu CPF (apenas números): ")
    if not SistemaBiblioteca.validar_cpf(cpf_leitor):
        print("CPF inválido! Um CPF deve conter exatamente 11 dígitos.")
        return

    bibliotecario = Bibliotecario("José Mateus", "845697123", 3000)
    print(f"Bibliotecário responsável: {bibliotecario.nome}")

    nome = input("Nome do leitor: ")
    numero_cartao = int(input("Número do seu cartão: "))
    leitor = Leitor(nome, cpf_leitor, numero_cartao)
    livros = []

    while True:
        print("\n1 - Cadastrar Livro")
        print("2 - Realizar Empréstimo")
        print("3 - Ver total de livros cadastrados")
        print("4 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_livro(livros)
        elif opcao == "2":
            realizar_emprestimo(livros, leitor)
        elif opcao == "3":
            SistemaBiblioteca.mostrar_total_livros()
        elif opcao == "4":
            print("Saindo do sistema... até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()