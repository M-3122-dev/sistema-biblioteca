from classe_livros import Livro
from classe_emprestimo import Emprestimo

def cadastrar_livro(lista_livros):
    titulo = input("Título do livro: ")
    autor = input("Autor do livro: ")
    ano = input("Ano de publicação: ")

    livro = Livro(titulo, autor, ano)  # aqui sem 'disponivel=True'
    lista_livros.append(livro)
    print(f"Livro '{titulo}' cadastrado com sucesso!")

def listar_livros_disponiveis(livros):
    print("\nLivros disponíveis:")
    for i, livro in enumerate(livros):
        status = "Disponível" if livro.disponivel else "Indisponível"
        print(f"{i+1} - {livro.titulo} ({status})")

def realizar_emprestimo(livros, leitor):
    if not livros:
        print("Nenhum livro disponível para empréstimo.")
        return

    listar_livros_disponiveis(livros)

    try:
        escolha = int(input("Escolha o número do livro para emprestar: ")) - 1

        if 0 <= escolha < len(livros):
            livro_escolhido = livros[escolha]

            if not livro_escolhido.disponivel:
                print("Esse livro já está emprestado.")
                return

            # Aqui atualiza o status para indisponível após o empréstimo
            livro_escolhido.disponivel = False

            emprestimo = Emprestimo(livro_escolhido, leitor)
            print(emprestimo.detalhes_emprestimo())

        else:
            print(f"Escolha inválida. Digite um número entre 1 e {len(livros)}.")

    except ValueError:
        print("Entrada inválida. Digite apenas o número do livro.")

