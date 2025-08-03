class Livro:
    contador_livros = 0

    def __init__(self, titulo, autor, ano):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self._disponivel = True
        Livro.contador_livros += 1

    @property
    def disponivel(self):
        return self._disponivel

    @disponivel.setter
    def disponivel(self, status):
        self._disponivel = status

    def __str__(self):
        status = "Disponível" if self.disponivel else "Indisponível"
        return f"'{self.titulo}' de {self.autor} ({self.ano}) - {status}"


