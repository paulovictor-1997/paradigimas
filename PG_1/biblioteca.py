import os
from livro import Livro


class Biblioteca:
    ARQUIVO = "livros.txt"
    SEPARADOR = "\t"

    def __init__(self):
        self.livros = []
        self.carregar_livros()

    # Lê os livros gravados no arquivo (se ele existir)
    def carregar_livros(self):
        if not os.path.exists(self.ARQUIVO):
            return

        try:
            with open(self.ARQUIVO, "r", encoding="utf-8") as f:
                for linha in f:
                    linha = linha.rstrip("\r\n")
                    if not linha.strip():
                        continue

                    campos = linha.split(self.SEPARADOR)
                    if len(campos) < 5:
                        continue  # linha inválida, ignora

                    try:
                        id_livro = int(campos[0])
                        ano = int(campos[3])
                        versao = None if campos[4] == "" else campos[4]
                        self.livros.append(Livro(id_livro, campos[1], campos[2], ano, versao))
                    except ValueError:
                        # linha com número inválido, ignora
                        pass

            if self.livros:
                print(f"{len(self.livros)} livro(s) carregado(s) do arquivo {self.ARQUIVO}.")
        except OSError as e:
            print(f"Erro ao ler o arquivo de livros: {e}")

    # Grava todos os livros no arquivo
    def salvar_livros(self):
        linhas = []
        for livro in self.livros:
            versao_txt = "" if livro.versao is None else livro.versao
            linha = (
                f"{livro.id}{self.SEPARADOR}"
                f"{self._limpar(livro.titulo)}{self.SEPARADOR}"
                f"{self._limpar(livro.autor)}{self.SEPARADOR}"
                f"{livro.ano_publicacao}{self.SEPARADOR}"
                f"{versao_txt}\n"
            )
            linhas.append(linha)

        try:
            with open(self.ARQUIVO, "w", encoding="utf-8") as f:
                f.writelines(linhas)
        except OSError as e:
            print(f"Erro ao salvar o arquivo de livros: {e}")

    # Evita que tabulações/quebras de linha digitadas quebrem o formato do arquivo
    def _limpar(self, texto):
        return texto.replace("\t", " ").replace("\n", " ").replace("\r", " ")

    # Verifica se já existe um livro com o mesmo ID
    def id_ja_existe(self, id_livro):
        for livro in self.livros:
            if livro.id == id_livro:
                return True
        return False

    # Verifica se já existe um livro com o mesmo título e autor (ignorando maiúsculas/minúsculas)
    def titulo_e_autor_ja_existem(self, titulo, autor):
        for livro in self.livros:
            if livro.titulo.lower() == titulo.lower() and livro.autor.lower() == autor.lower():
                return True
        return False

    # Verifica se já existe um livro com o mesmo título, autor, ano E versão.
    # Livro sem versão informada é tratado como "1º" na comparação.
    def livro_identico_ja_existe(self, titulo, autor, ano, versao):
        versao_nova = "1º" if versao is None else versao
        for livro in self.livros:
            versao_existente = "1º" if livro.versao is None else livro.versao
            if (
                livro.titulo.lower() == titulo.lower()
                and livro.autor.lower() == autor.lower()
                and livro.ano_publicacao == ano
                and versao_existente == versao_nova
            ):
                return True
        return False

    def cadastrar_livro(self, livro):
        self.livros.append(livro)
        self.salvar_livros()
        print("Livro cadastrado com sucesso!")

    def listar_livros(self):
        if not self.livros:
            print("Nenhum livro cadastrado na biblioteca.")
            return

        print("\n--- Lista de Livros ---")
        for livro in self.livros:
            print(livro)

    def buscar_livro_por_id(self, id_livro):
        print("\n--- Resultado da Busca por ID ---")
        for livro in self.livros:
            if livro.id == id_livro:
                print(livro)
                return

        print(f"Nenhum livro encontrado com o ID: {id_livro}")

    def buscar_livro_por_titulo(self, termo_busca):
        resultados = self.filtrar_por_titulo(termo_busca)
        print("\n--- Resultado da Busca por Título ---")

        if not resultados:
            print(f"Nenhum livro encontrado com o título: {termo_busca}")
            return

        for livro in resultados:
            print(livro)

    # Retorna os livros cujo título contém o termo (ignorando maiúsculas/minúsculas)
    def filtrar_por_titulo(self, termo):
        resultados = []
        for livro in self.livros:
            if termo.lower() in livro.titulo.lower():
                resultados.append(livro)
        return resultados

    # Retorna os livros cujo autor contém o termo (ignorando maiúsculas/minúsculas)
    def filtrar_por_autor(self, termo):
        resultados = []
        for livro in self.livros:
            if termo.lower() in livro.autor.lower():
                resultados.append(livro)
        return resultados

    # Exclui um livro pelo ID
    def excluir_livro(self, id_livro):
        for livro in self.livros:
            if livro.id == id_livro:
                self.livros.remove(livro)
                self.salvar_livros()
                print(f"Livro excluído com sucesso: {livro}")
                return

        print(f"Nenhum livro encontrado com o ID: {id_livro}")
