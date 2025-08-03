class Emprestimo:
    
    def __init__(self, livro, leitor):
        self.livro = livro
        self.leitor = leitor

    @property
    def status(self):
        return "Disponível" if self.livro.disponivel else "Indisponível"

    def detalhes_emprestimo(self):
        return (f"Leitor: {self.leitor.nome}\n"
                f"Livro: {self.livro.titulo} - {self.livro.autor}\n"
                f"Status: {self.status}")
