# Classe do livro
class Livro:
    def __init__(self, id, titulo, autor, ano_publicacao, versao=None):
        self.id = id
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.versao = versao

    # Formata os dados do livro para mostrar na tela quando der print()
    def __str__(self):
        texto = f"ID: {self.id} | Título: {self.titulo} | Autor: {self.autor} | Ano: {self.ano_publicacao}"
        if self.versao is not None:
            texto += f" | Versão: {self.versao}"
        return texto
