"""
============================================================================
 SISTEMA DE GERENCIAMENTO DE BIBLIOTECA
 Paradigma: ORIENTADO A OBJETOS  |  Linguagem: Python
----------------------------------------------------------------------------
 Mesmo programa da versao em Java (pasta java/), para permitir a comparacao.

 Conceitos demonstrados (procure pelas marcas [CONCEITO]):
   - Classes, objetos e construtores (__init__)
   - Encapsulamento: atributos privados (__nome) + propriedades (@property)
   - Abstracao: classe abstrata (ABC) com metodos abstratos
   - Heranca: Aluno e Professor herdam de Usuario
   - Polimorfismo: prazo_emprestimo() e calcular_multa() mudam por tipo
   - Sobrescrita de metodos (override)
   - Composicao/associacao: Emprestimo "tem um" Livro e "tem um" Usuario
   - Tratamento de excecoes com excecao personalizada (BibliotecaError)
   - Colecoes (list) e persistencia em arquivo texto

 Execucao:  python biblioteca_oo.py     (ou python3 ...)
============================================================================
"""

import os
import sys
from abc import ABC, abstractmethod

ARQ_LIVROS = "livros.txt"
ARQ_USUARIOS = "usuarios.txt"


# ============================================================================
#  EXCECAO PERSONALIZADA
# ============================================================================

class BibliotecaError(Exception):
    """[CONCEITO] Excecao propria do dominio: herda de Exception.
    Representa qualquer violacao de regra de negocio da biblioteca."""


# ============================================================================
#  CLASSE LIVRO
# ============================================================================

class Livro:
    """Representa um livro do acervo."""

    def __init__(self, codigo, titulo, autor, ano):
        # [CONCEITO] Encapsulamento: o prefixo '__' torna o atributo privado
        # (o Python o renomeia internamente, impedindo acesso direto de fora).
        self.__codigo = codigo
        self.__titulo = titulo
        self.__autor = autor
        self.__ano = ano
        self.__disponivel = True

    # --- getters (propriedades) ---
    @property
    def codigo(self):
        return self.__codigo

    @property
    def titulo(self):
        return self.__titulo

    @titulo.setter
    def titulo(self, novo_titulo):
        # O setter permite VALIDAR o dado antes de alterar o atributo
        if not novo_titulo.strip():
            raise ValueError("O titulo nao pode ser vazio.")
        self.__titulo = novo_titulo

    @property
    def autor(self):
        return self.__autor

    @property
    def ano(self):
        return self.__ano

    @property
    def disponivel(self):
        return self.__disponivel

    # --- comportamentos ---
    def emprestar(self):
        if not self.__disponivel:
            raise BibliotecaError("Erro: o livro ja esta emprestado.")
        self.__disponivel = False

    def devolver(self):
        self.__disponivel = True


# ============================================================================
#  HIERARQUIA DE USUARIOS (abstracao, heranca e polimorfismo)
# ============================================================================

class Usuario(ABC):
    """[CONCEITO] Classe abstrata: nao pode ser instanciada diretamente.
    Define o 'contrato' que Aluno e Professor precisam cumprir."""

    def __init__(self, codigo, nome):
        self.__codigo = codigo
        self.__nome = nome

    @property
    def codigo(self):
        return self.__codigo

    @property
    def nome(self):
        return self.__nome

    # [CONCEITO] Metodos abstratos: cada subclasse OBRIGATORIAMENTE os implementa
    @property
    @abstractmethod
    def tipo(self):
        """Codigo numerico do tipo (1 = Aluno, 2 = Professor)."""

    @property
    @abstractmethod
    def nome_tipo(self):
        """Nome legivel do tipo."""

    @abstractmethod
    def prazo_emprestimo(self):
        """Prazo, em dias, para devolver um livro."""

    @abstractmethod
    def calcular_multa(self, dias_atraso):
        """Valor da multa para o numero de dias de atraso informado."""


class Aluno(Usuario):
    """[CONCEITO] Heranca: Aluno 'e um' Usuario."""

    MULTA_POR_DIA = 1.00
    PRAZO = 7

    @property
    def tipo(self):
        return 1

    @property
    def nome_tipo(self):
        return "Aluno"

    # [CONCEITO] Sobrescrita (override) de metodo abstrato
    def prazo_emprestimo(self):
        return Aluno.PRAZO

    def calcular_multa(self, dias_atraso):
        return dias_atraso * Aluno.MULTA_POR_DIA


class Professor(Usuario):
    """Professor 'e um' Usuario, com prazo maior e multa menor."""

    MULTA_POR_DIA = 0.50
    PRAZO = 15

    @property
    def tipo(self):
        return 2

    @property
    def nome_tipo(self):
        return "Professor"

    def prazo_emprestimo(self):
        return Professor.PRAZO

    def calcular_multa(self, dias_atraso):
        return dias_atraso * Professor.MULTA_POR_DIA


# ============================================================================
#  CLASSE EMPRESTIMO (associa um Livro a um Usuario)
# ============================================================================

class Emprestimo:
    def __init__(self, livro, usuario):
        self.__livro = livro
        self.__usuario = usuario

    @property
    def livro(self):
        return self.__livro

    @property
    def usuario(self):
        return self.__usuario

    def calcular_atraso(self, dias_com_livro):
        prazo = self.__usuario.prazo_emprestimo()      # POLIMORFISMO
        return max(0, dias_com_livro - prazo)

    def calcular_multa(self, dias_com_livro):
        atraso = self.calcular_atraso(dias_com_livro)
        # POLIMORFISMO: a mesma chamada produz resultados diferentes
        # dependendo de o usuario ser Aluno ou Professor.
        return self.__usuario.calcular_multa(atraso)


# ============================================================================
#  CLASSE BIBLIOTECA (controla todo o sistema)
# ============================================================================

class Biblioteca:
    def __init__(self):
        # Listas privadas: so a propria classe as manipula
        self.__livros = []
        self.__usuarios = []
        self.__emprestimos = []

    # --- consultas (devolvem copias, para proteger o encapsulamento) ---
    @property
    def livros(self):
        return list(self.__livros)

    @property
    def usuarios(self):
        return list(self.__usuarios)

    def buscar_livro(self, codigo):
        for livro in self.__livros:
            if livro.codigo == codigo:
                return livro
        raise BibliotecaError("Livro nao encontrado.")

    def buscar_usuario(self, codigo):
        for usuario in self.__usuarios:
            if usuario.codigo == codigo:
                return usuario
        raise BibliotecaError("Usuario nao encontrado.")

    def buscar_livros_por_titulo(self, trecho):
        trecho = trecho.lower()
        return [l for l in self.__livros if trecho in l.titulo.lower()]

    def buscar_emprestimo_ativo(self, cod_livro):
        """Levanta erro se o livro nao existe ou nao esta emprestado."""
        livro = self.buscar_livro(cod_livro)
        for e in self.__emprestimos:
            if e.livro is livro:
                return e
        raise BibliotecaError("Erro: o livro nao esta emprestado.")

    def status_do_livro(self, livro):
        if livro.disponivel:
            return "Disponivel"
        for e in self.__emprestimos:
            if e.livro is livro:
                return "Emprestado a " + e.usuario.nome
        return "Emprestado"

    # --- cadastros ---
    def cadastrar_livro(self, livro):
        if any(l.codigo == livro.codigo for l in self.__livros):
            raise BibliotecaError("Erro: ja existe um livro com esse codigo.")
        self.__livros.append(livro)

    def cadastrar_usuario(self, usuario):
        if any(u.codigo == usuario.codigo for u in self.__usuarios):
            raise BibliotecaError("Erro: ja existe um usuario com esse codigo.")
        self.__usuarios.append(usuario)

    # --- emprestimo e devolucao ---
    def emprestar_livro(self, cod_livro, cod_usuario):
        livro = self.buscar_livro(cod_livro)
        usuario = self.buscar_usuario(cod_usuario)
        livro.emprestar()                    # levanta BibliotecaError se ja emprestado
        emprestimo = Emprestimo(livro, usuario)
        self.__emprestimos.append(emprestimo)
        return emprestimo

    def devolver_livro(self, cod_livro):
        emprestimo = self.buscar_emprestimo_ativo(cod_livro)
        emprestimo.livro.devolver()
        self.__emprestimos.remove(emprestimo)
        return emprestimo

    # --- persistencia (mesmo formato dos programas em C e na versao estruturada) ---
    def salvar(self):
        with open(ARQ_LIVROS, "w", encoding="utf-8") as f:
            for l in self.__livros:
                cod_usuario = 0
                for e in self.__emprestimos:
                    if e.livro is l:
                        cod_usuario = e.usuario.codigo
                f.write(f"{l.codigo}|{l.titulo}|{l.autor}|{l.ano}|{cod_usuario}\n")

        with open(ARQ_USUARIOS, "w", encoding="utf-8") as f:
            for u in self.__usuarios:
                f.write(f"{u.codigo}|{u.nome}|{u.tipo}\n")

        print(f"Dados salvos em {ARQ_LIVROS} e {ARQ_USUARIOS}.")

    def carregar(self):
        # Usuarios primeiro: os emprestimos dependem deles
        if os.path.exists(ARQ_USUARIOS):
            with open(ARQ_USUARIOS, "r", encoding="utf-8") as f:
                for linha in f:
                    c = linha.rstrip("\n").split("|")
                    if len(c) == 3:
                        # Fabrica simples: escolhe a subclasse conforme o tipo
                        classe = Aluno if int(c[2]) == 1 else Professor
                        self.__usuarios.append(classe(int(c[0]), c[1]))

        if os.path.exists(ARQ_LIVROS):
            with open(ARQ_LIVROS, "r", encoding="utf-8") as f:
                for linha in f:
                    c = linha.rstrip("\n").split("|")
                    if len(c) == 5:
                        livro = Livro(int(c[0]), c[1], c[2], int(c[3]))
                        self.__livros.append(livro)
                        if int(c[4]) != 0:
                            usuario = self.buscar_usuario(int(c[4]))
                            livro.emprestar()
                            self.__emprestimos.append(Emprestimo(livro, usuario))

        if self.__livros or self.__usuarios:
            print(f"Dados carregados: {len(self.__livros)} livro(s) e "
                  f"{len(self.__usuarios)} usuario(s).")


# ============================================================================
#  INTERFACE COM O USUARIO (menu em modo texto)
# ============================================================================

def ler_texto(mensagem):
    return input(mensagem).strip().replace("|", "-")


def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Valor invalido. Digite um numero inteiro.")
        except EOFError:
            print("\nEntrada encerrada.")
            sys.exit(0)


def exibir_menu():
    print("\n===== SISTEMA DE BIBLIOTECA =====")
    print("1 - Cadastrar livro")
    print("2 - Cadastrar usuario")
    print("3 - Listar livros")
    print("4 - Buscar livro")
    print("5 - Emprestar livro")
    print("6 - Devolver livro")
    print("7 - Listar usuarios")
    print("8 - Salvar dados")
    print("0 - Sair")


def exibir_livros(biblioteca, livros):
    print(f"{'Cod':<6} {'Titulo':<30} {'Autor':<20} {'Ano':<6} Status")
    print("-" * 78)
    for l in livros:
        print(f"{l.codigo:<6} {l.titulo:<30.30} {l.autor:<20.20} {l.ano:<6} "
              f"{biblioteca.status_do_livro(l)}")


def acao_cadastrar_livro(biblioteca):
    codigo = ler_inteiro("Codigo: ")
    titulo = ler_texto("Titulo: ")
    autor = ler_texto("Autor: ")
    ano = ler_inteiro("Ano: ")
    biblioteca.cadastrar_livro(Livro(codigo, titulo, autor, ano))
    print("Livro cadastrado com sucesso!")


def acao_cadastrar_usuario(biblioteca):
    codigo = ler_inteiro("Codigo: ")
    nome = ler_texto("Nome: ")
    tipo = ler_inteiro("Tipo (1-Aluno, 2-Professor): ")

    # POLIMORFISMO: a Biblioteca recebe um 'Usuario', sem saber qual subclasse
    if tipo == 1:
        usuario = Aluno(codigo, nome)
    elif tipo == 2:
        usuario = Professor(codigo, nome)
    else:
        raise BibliotecaError("Erro: tipo de usuario invalido.")

    biblioteca.cadastrar_usuario(usuario)
    print("Usuario cadastrado com sucesso!")


def acao_listar_livros(biblioteca):
    livros = biblioteca.livros
    if not livros:
        print("Nenhum livro cadastrado.")
    else:
        exibir_livros(biblioteca, livros)


def acao_buscar_livro(biblioteca):
    opcao = ler_inteiro("Buscar por (1-Codigo, 2-Titulo): ")
    if opcao == 1:
        livro = biblioteca.buscar_livro(ler_inteiro("Codigo: "))
        exibir_livros(biblioteca, [livro])
    elif opcao == 2:
        encontrados = biblioteca.buscar_livros_por_titulo(ler_texto("Titulo (ou parte dele): "))
        if not encontrados:
            raise BibliotecaError("Livro nao encontrado.")
        exibir_livros(biblioteca, encontrados)
    else:
        print("Opcao invalida.")


def acao_emprestar(biblioteca):
    cod_livro = ler_inteiro("Codigo do livro: ")
    cod_usuario = ler_inteiro("Codigo do usuario: ")
    e = biblioteca.emprestar_livro(cod_livro, cod_usuario)
    print(f"Emprestimo realizado! '{e.livro.titulo}' emprestado a {e.usuario.nome} "
          f"({e.usuario.nome_tipo}). Prazo: {e.usuario.prazo_emprestimo()} dias.")


def acao_devolver(biblioteca):
    cod_livro = ler_inteiro("Codigo do livro: ")
    biblioteca.buscar_emprestimo_ativo(cod_livro)     # valida antes de perguntar os dias
    dias = ler_inteiro("Quantos dias o livro ficou emprestado? ")
    if dias < 0:
        raise BibliotecaError("Erro: numero de dias invalido.")

    e = biblioteca.devolver_livro(cod_livro)
    atraso = e.calcular_atraso(dias)
    print(f"Livro '{e.livro.titulo}' devolvido por {e.usuario.nome}.")
    if atraso > 0:
        print(f"Atraso de {atraso} dia(s). Multa: R$ {e.calcular_multa(dias):.2f}")
    else:
        print("Devolucao no prazo. Sem multa.")


def acao_listar_usuarios(biblioteca):
    usuarios = biblioteca.usuarios
    if not usuarios:
        print("Nenhum usuario cadastrado.")
        return
    print(f"{'Cod':<6} {'Nome':<30} {'Tipo':<12} {'Prazo':<8} Multa/dia")
    print("-" * 78)
    for u in usuarios:
        print(f"{u.codigo:<6} {u.nome:<30.30} {u.nome_tipo:<12} "
              f"{u.prazo_emprestimo():<8} R$ {u.calcular_multa(1):.2f}")


def main():
    biblioteca = Biblioteca()
    biblioteca.carregar()
    opcao = -1

    while opcao != 0:
        exibir_menu()
        opcao = ler_inteiro("Opcao: ")

        # [CONCEITO] try/except: erros de regra de negocio chegam aqui como
        # excecoes e sao mostrados ao usuario sem derrubar o programa.
        try:
            if opcao == 1:
                acao_cadastrar_livro(biblioteca)
            elif opcao == 2:
                acao_cadastrar_usuario(biblioteca)
            elif opcao == 3:
                acao_listar_livros(biblioteca)
            elif opcao == 4:
                acao_buscar_livro(biblioteca)
            elif opcao == 5:
                acao_emprestar(biblioteca)
            elif opcao == 6:
                acao_devolver(biblioteca)
            elif opcao == 7:
                acao_listar_usuarios(biblioteca)
            elif opcao == 8:
                biblioteca.salvar()
            elif opcao == 0:
                biblioteca.salvar()
                print("Encerrando o sistema. Ate logo!")
            else:
                print("Opcao invalida.")
        except BibliotecaError as erro:
            print(erro)
        except ValueError as erro:
            print("Erro:", erro)


if __name__ == "__main__":
    main()
