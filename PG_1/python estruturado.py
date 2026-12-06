"""
Sistema de biblioteca: livros, usuarios, emprestimos e multas.
Dados salvos em dados_biblioteca.json (persistencia entre execucoes).
Tipos de usuario: 1 = aluno, 2 = professor.
"""

import json
import os
import re
from dataclasses import dataclass, asdict

ARQUIVO = "dados_biblioteca.json"

# Regras por tipo de usuario: prazo (dias) e multa por dia de atraso (R$)
REGRAS = {
    1: {"nome": "Aluno", "prazo": 7, "multa_dia": 1.00},
    2: {"nome": "Professor", "prazo": 15, "multa_dia": 0.50},
}


# ---------------------------------------------------------------------------
# BLOCO 1 - MODELOS
# ---------------------------------------------------------------------------
@dataclass
class Livro:
    codigo: int
    titulo: str
    autor: str
    emprestado_para: int | None = None  # codigo do usuario, ou None

    @property
    def status(self) -> str:
        return "Disponivel" if self.emprestado_para is None else "Emprestado"


@dataclass
class Usuario:
    codigo: int
    nome: str
    tipo: int  # 1 = aluno, 2 = professor


# ---------------------------------------------------------------------------
# BLOCO 2 - REGRAS DE NEGOCIO E PERSISTENCIA
# Retornam (sucesso, mensagem) para a interface apenas exibir o resultado.
# ---------------------------------------------------------------------------
class Biblioteca:
    def __init__(self, arquivo: str = ARQUIVO):
        self.arquivo = arquivo
        self.livros: dict[int, Livro] = {}
        self.usuarios: dict[int, Usuario] = {}
        self._carregar()

    # --- persistencia ---
    def _carregar(self) -> None:
        if not os.path.exists(self.arquivo):
            return
        try:
            with open(self.arquivo, "r", encoding="utf-8") as f:
                dados = json.load(f)
            self.livros = {d["codigo"]: Livro(**d) for d in dados["livros"]}
            self.usuarios = {d["codigo"]: Usuario(**d) for d in dados["usuarios"]}
            print(f"Dados carregados: {len(self.livros)} livro(s), "
                  f"{len(self.usuarios)} usuario(s).")
        except (json.JSONDecodeError, KeyError, TypeError):
            print("Aviso: arquivo de dados invalido. Iniciando vazio.")

    def salvar(self) -> None:
        dados = {
            "livros": [asdict(l) for l in self.livros.values()],
            "usuarios": [asdict(u) for u in self.usuarios.values()],
        }
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)

    # --- cadastros ---
    def cadastrar_livro(self, codigo, titulo, autor):
        if codigo in self.livros:
            return False, "Erro: ja existe livro com esse codigo."
        self.livros[codigo] = Livro(codigo, titulo, autor)
        self.salvar()
        return True, "Livro cadastrado com sucesso!"

    def cadastrar_usuario(self, codigo, nome, tipo):
        if codigo in self.usuarios:
            return False, "Erro: ja existe usuario com esse codigo."
        if tipo not in REGRAS:
            return False, "Erro: tipo invalido (1 = aluno, 2 = professor)."
        self.usuarios[codigo] = Usuario(codigo, nome, tipo)
        self.salvar()
        return True, f"{REGRAS[tipo]['nome']} cadastrado(a) com sucesso!"

    # --- consultas ---
    def listar_livros(self):
        return sorted(self.livros.values(), key=lambda l: l.codigo)

    def buscar_por_codigo(self, codigo):
        return self.livros.get(codigo)

    def buscar_por_titulo(self, termo):
        termo = termo.lower().strip()
        return [l for l in self.listar_livros() if termo in l.titulo.lower()]

    # --- emprestimo e devolucao ---
    def emprestar(self, cod_livro, cod_usuario):
        livro = self.livros.get(cod_livro)
        usuario = self.usuarios.get(cod_usuario)
        if livro is None:
            return False, "Livro nao encontrado."
        if usuario is None:
            return False, "Usuario nao encontrado."
        if livro.emprestado_para is not None:
            return False, "Erro: o livro ja esta emprestado."
        livro.emprestado_para = cod_usuario
        self.salvar()
        prazo = REGRAS[usuario.tipo]["prazo"]
        return True, (f"Emprestimo realizado! '{livro.titulo}' para "
                      f"{usuario.nome}. Prazo: {prazo} dias.")

    def devolver(self, cod_livro, dias_com_livro):
        livro = self.livros.get(cod_livro)
        if livro is None:
            return False, "Livro nao encontrado."
        if livro.emprestado_para is None:
            return False, "Erro: este livro nao esta emprestado."
        usuario = self.usuarios[livro.emprestado_para]
        regra = REGRAS[usuario.tipo]
        livro.emprestado_para = None
        self.salvar()

        atraso = dias_com_livro - regra["prazo"]
        if atraso > 0:
            multa = atraso * regra["multa_dia"]
            return True, (f"Devolucao registrada. Atraso de {atraso} dia(s). "
                          f"Multa: R$ {multa:.2f}")
        return True, "Devolucao registrada no prazo. Sem multa."


# ---------------------------------------------------------------------------
# BLOCO 3 - ENTRADA E SAIDA
# ---------------------------------------------------------------------------
def ler_inteiro(msg, minimo=None, maximo=None):
    """Campo numerico: se digitar letras/simbolos, mostra erro e pede de novo."""
    while True:
        valor = input(msg).strip()
        if not valor.isdigit():
            print("Erro: este campo aceita apenas numeros. Tente novamente.")
            continue
        numero = int(valor)
        if minimo is not None and numero < minimo:
            print(f"Erro: o valor deve ser no minimo {minimo}. Tente novamente.")
        elif maximo is not None and numero > maximo:
            print(f"Erro: o valor deve ser no maximo {maximo}. Tente novamente.")
        else:
            return numero


def ler_nome(msg):
    """Campo de nome: se digitar numeros/simbolos, mostra erro e pede de novo."""
    while True:
        valor = input(msg).strip()
        if not valor:
            print("Erro: o campo nao pode ficar vazio. Tente novamente.")
        elif not re.fullmatch(r"[A-Za-z\u00C0-\u00FF][A-Za-z\u00C0-\u00FF '.\-]*", valor):
            print("Erro: este campo aceita apenas letras (sem numeros). Tente novamente.")
        else:
            return valor


def ler_texto(msg):
    """Campo de texto livre (ex.: titulo, que pode conter numeros)."""
    while True:
        valor = input(msg).strip()
        if valor:
            return valor
        print("Erro: o campo nao pode ficar vazio. Tente novamente.")


def mostrar_livros(livros):
    if not livros:
        print("Livro nao encontrado.")
        return
    for l in livros:
        print(f"[{l.codigo}] {l.titulo} - {l.autor} ({l.status})")


# ---------------------------------------------------------------------------
# BLOCO 4 - ACOES DO MENU
# ---------------------------------------------------------------------------
def acao_cadastrar_livro(bib):
    cod = ler_inteiro("Codigo do livro: ", minimo=1)
    titulo = ler_texto("Titulo: ")
    autor = ler_nome("Autor: ")
    print(bib.cadastrar_livro(cod, titulo, autor)[1])


def acao_cadastrar_usuario(bib):
    cod = ler_inteiro("Codigo do usuario: ", minimo=1)
    nome = ler_nome("Nome: ")
    tipo = ler_inteiro("Tipo (1 = aluno, 2 = professor): ", 1, 2)
    print(bib.cadastrar_usuario(cod, nome, tipo)[1])


def acao_listar(bib):
    mostrar_livros(bib.listar_livros())


def acao_buscar(bib):
    print("Buscar por: 1 - Codigo | 2 - Titulo")
    opcao = ler_inteiro("Escolha: ", 1, 2)
    if opcao == 1:
        livro = bib.buscar_por_codigo(ler_inteiro("Codigo: ", minimo=1))
        mostrar_livros([livro] if livro else [])
    elif opcao == 2:
        mostrar_livros(bib.buscar_por_titulo(ler_texto("Titulo: ")))
    else:
        print("Opcao invalida.")


def acao_emprestar(bib):
    cod_livro = ler_inteiro("Codigo do livro: ", minimo=1)
    cod_usuario = ler_inteiro("Codigo do usuario: ", minimo=1)
    print(bib.emprestar(cod_livro, cod_usuario)[1])


def acao_devolver(bib):
    cod_livro = ler_inteiro("Codigo do livro: ", minimo=1)
    dias = ler_inteiro("Dias com o livro: ", minimo=0)
    print(bib.devolver(cod_livro, dias)[1])


# ---------------------------------------------------------------------------
# BLOCO 5 - MENU E PROGRAMA PRINCIPAL
# ---------------------------------------------------------------------------
def menu():
    print("\n===== BIBLIOTECA =====")
    print("1 - Cadastrar livro")
    print("2 - Cadastrar usuario")
    print("3 - Listar livros")
    print("4 - Buscar livro")
    print("5 - Emprestar livro")
    print("6 - Devolver livro")
    print("0 - Sair")


def main():
    bib = Biblioteca()
    acoes = {
        "1": acao_cadastrar_livro,
        "2": acao_cadastrar_usuario,
        "3": acao_listar,
        "4": acao_buscar,
        "5": acao_emprestar,
        "6": acao_devolver,
    }
    while True:
        menu()
        opcao = input("Escolha: ").strip()
        if opcao == "0":
            print("Dados salvos. Ate logo!")
            break
        acao = acoes.get(opcao)
        if acao:
            acao(bib)
        else:
            print("Opcao invalida.")


if __name__ == "__main__":
    main()
