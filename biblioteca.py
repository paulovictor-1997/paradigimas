"""
Sistema de gerenciamento de livros.
Funcionalidades: incluir, excluir, listar e procurar livros.
Os dados são salvos em um arquivo JSON (livros.json).
"""

import json
import os
from dataclasses import dataclass, asdict

# Nome do arquivo onde os livros ficam guardados entre uma execução e outra
ARQUIVO = "livros.json"


# ---------------------------------------------------------------------------
# BLOCO 1 - MODELO
# Define como um livro é representado: quais dados ele tem e como é exibido.
# ---------------------------------------------------------------------------
@dataclass
class Livro:
    id: int        # identificador único do livro
    titulo: str
    autor: str
    ano: int
    genero: str

    def __str__(self) -> str:
        # Formato usado ao imprimir o livro na tela
        return (f"[ID {self.id}] {self.titulo} | {self.autor} | "
                f"{self.ano} | {self.genero}")


# ---------------------------------------------------------------------------
# BLOCO 2 - REGRAS DE NEGÓCIO E PERSISTÊNCIA
# A classe Biblioteca guarda a lista de livros, faz as operações
# (incluir, excluir, listar, procurar) e cuida de ler/gravar o arquivo JSON.
# ---------------------------------------------------------------------------
class Biblioteca:
    def __init__(self, arquivo: str = ARQUIVO):
        self.arquivo = arquivo
        self.livros: list[Livro] = []
        self._carregar()  # ao criar a biblioteca, já carrega os dados salvos

    # --- Persistência ------------------------------------------------------
    def _carregar(self) -> None:
        """Lê os livros do arquivo JSON. Se não existir, começa vazia."""
        if not os.path.exists(self.arquivo):
            return
        try:
            with open(self.arquivo, "r", encoding="utf-8") as f:
                self.livros = [Livro(**d) for d in json.load(f)]
        except (json.JSONDecodeError, TypeError):
            print("Aviso: arquivo de dados corrompido. Iniciando vazio.")
            self.livros = []

    def _salvar(self) -> None:
        """Grava a lista atual de livros no arquivo JSON."""
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump([asdict(l) for l in self.livros], f,
                      ensure_ascii=False, indent=2)

    # --- Apoio ao ID -------------------------------------------------------
    def id_existe(self, id_livro: int) -> bool:
        """Verifica se já existe um livro com esse ID."""
        return any(l.id == id_livro for l in self.livros)

    def _proximo_id(self) -> int:
        """Gera um ID automático: o maior ID existente + 1."""
        return max((l.id for l in self.livros), default=0) + 1

    # --- Operações ---------------------------------------------------------
    def incluir(self, titulo: str, autor: str, ano: int, genero: str,
                id_livro: int | None = None) -> Livro | None:
        """
        Inclui um livro. Se id_livro não for informado, gera automaticamente.
        Retorna None se o ID informado já estiver em uso.
        """
        if id_livro is None:
            id_livro = self._proximo_id()
        elif self.id_existe(id_livro):
            return None

        livro = Livro(id_livro, titulo, autor, ano, genero)
        self.livros.append(livro)
        self._salvar()
        return livro

    def excluir(self, id_livro: int) -> bool:
        """Exclui o livro com o ID informado. Retorna True se conseguiu."""
        for livro in self.livros:
            if livro.id == id_livro:
                self.livros.remove(livro)
                self._salvar()
                return True
        return False

    def listar(self) -> list[Livro]:
        """Retorna todos os livros em ordem alfabética de título."""
        return sorted(self.livros, key=lambda l: l.titulo.lower())

    def procurar(self, termo: str) -> list[Livro]:
        """
        Procura por ID, título, autor, gênero ou ano.
        A busca ignora maiúsculas/minúsculas.
        """
        termo = termo.lower().strip()
        return [
            l for l in self.livros
            if termo == str(l.id)
            or termo in l.titulo.lower()
            or termo in l.autor.lower()
            or termo in l.genero.lower()
            or termo == str(l.ano)
        ]


# ---------------------------------------------------------------------------
# BLOCO 3 - FUNÇÕES DE ENTRADA E SAÍDA
# Funções auxiliares que leem dados do teclado com validação
# e mostram os livros na tela.
# ---------------------------------------------------------------------------
def ler_texto(msg: str) -> str:
    """Pede um texto e repete a pergunta enquanto estiver vazio."""
    while True:
        valor = input(msg).strip()
        if valor:
            return valor
        print("O campo não pode ficar vazio.")


def ler_inteiro(msg: str) -> int:
    """Pede um número inteiro e repete a pergunta se for inválido."""
    while True:
        try:
            return int(input(msg).strip())
        except ValueError:
            print("Digite um número inteiro válido.")


def mostrar(livros: list[Livro]) -> None:
    """Imprime uma lista de livros ou avisa que nada foi encontrado."""
    if not livros:
        print("\nNenhum livro encontrado.")
        return
    print(f"\n{len(livros)} livro(s):")
    print("-" * 60)
    for l in livros:
        print(l)
    print("-" * 60)


# ---------------------------------------------------------------------------
# BLOCO 4 - AÇÕES DO MENU
# Cada função abaixo corresponde a uma opção do menu: pede os dados
# ao usuário e chama a operação certa da Biblioteca.
# ---------------------------------------------------------------------------
def acao_incluir(bib: Biblioteca) -> None:
    # O ID é opcional: se o usuário apertar Enter, o sistema gera um
    entrada = input("ID do livro (Enter para gerar automático): ").strip()
    id_livro = None
    if entrada:
        try:
            id_livro = int(entrada)
        except ValueError:
            print("ID inválido. Digite apenas números.")
            return
        if bib.id_existe(id_livro):
            print(f"Já existe um livro com o ID {id_livro}.")
            return

    titulo = ler_texto("Título: ")
    autor = ler_texto("Autor: ")
    ano = ler_inteiro("Ano: ")
    genero = ler_texto("Gênero: ")

    livro = bib.incluir(titulo, autor, ano, genero, id_livro)
    print(f"\nLivro incluído com sucesso! ID: {livro.id}")


def acao_excluir(bib: Biblioteca) -> None:
    # Mostra os livros para o usuário ver qual ID quer excluir
    mostrar(bib.listar())
    if not bib.livros:
        return
    id_livro = ler_inteiro("ID do livro a excluir: ")
    if bib.excluir(id_livro):
        print("Livro excluído com sucesso!")
    else:
        print("Livro não encontrado.")


def acao_procurar(bib: Biblioteca) -> None:
    termo = ler_texto("Buscar por ID, título, autor, gênero ou ano: ")
    mostrar(bib.procurar(termo))


# ---------------------------------------------------------------------------
# BLOCO 5 - MENU E PROGRAMA PRINCIPAL
# Exibe o menu em loop e direciona cada opção para a ação correspondente.
# ---------------------------------------------------------------------------
def menu() -> None:
    print("\n===== BIBLIOTECA =====")
    print("1 - Incluir livro")
    print("2 - Excluir livro")
    print("3 - Listar livros")
    print("4 - Procurar livro")
    print("0 - Sair")


def main() -> None:
    bib = Biblioteca()

    # Dicionário que liga cada opção do menu à sua função
    acoes = {
        "1": acao_incluir,
        "2": acao_excluir,
        "3": lambda b: mostrar(b.listar()),
        "4": acao_procurar,
    }

    while True:
        menu()
        opcao = input("Escolha: ").strip()
        if opcao == "0":
            print("Até logo!")
            break
        acao = acoes.get(opcao)
        if acao:
            acao(bib)
        else:
            print("Opção inválida.")


# Só executa o programa se o arquivo for rodado diretamente
if __name__ == "__main__":
    main()
