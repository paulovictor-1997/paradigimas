"""
============================================================================
 SISTEMA DE GERENCIAMENTO DE BIBLIOTECA
 Paradigma: ESTRUTURADO  |  Linguagem: Python
----------------------------------------------------------------------------
 Mesmo programa da versao em C (biblioteca.c), para permitir a comparacao.

 Conceitos demonstrados (procure pelas marcas [CONCEITO]):
   - Tipagem dinamica (int, float, str)
   - Registros representados por dicionarios (dict)
   - Listas no lugar de vetores
   - Constantes (por convencao, nomes em MAIUSCULAS)
   - Estruturas de selecao (if/elif/else)
   - Estruturas de repeticao (for, while)
   - Funcoes: parametros, retorno de valor (inclusive varios valores)
   - Passagem de parametros: objetos mutaveis x imutaveis
   - Entrada e saida (print, input)
   - Manipulacao de arquivos texto (open, with, write, read)
   - Tratamento de excecoes (try/except) na leitura de numeros

 Execucao:  python biblioteca_estruturado.py     (ou python3 ...)
============================================================================
"""

import os
import sys

# [CONCEITO] Constantes (em Python sao apenas uma convencao de nomes)
ARQ_LIVROS = "livros.txt"
ARQ_USUARIOS = "usuarios.txt"
ALUNO = 1
PROFESSOR = 2


# ============================================================================
#  FUNCOES AUXILIARES DE ENTRADA
# ============================================================================

def ler_texto(mensagem):
    """Le uma linha de texto. O caractere '|' vira '-' (e o separador do arquivo)."""
    return input(mensagem).strip().replace("|", "-")


def ler_inteiro(mensagem):
    """Le um inteiro, repetindo ate o usuario digitar um valor valido.

    [CONCEITO] Tratamento de excecao: int() lanca ValueError se o texto
    nao for um numero. Em C usamos o retorno de sscanf() para isso.
    """
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Valor invalido. Digite um numero inteiro.")
        except EOFError:
            print("\nEntrada encerrada.")
            sys.exit(0)


# ============================================================================
#  REGRAS DE NEGOCIO (dependem do tipo de usuario)
# ============================================================================

def prazo_emprestimo(tipo):
    # [CONCEITO] Selecao multipla. Python 3.10+ tambem oferece 'match/case',
    # equivalente ao 'switch' do C; aqui usamos if/elif por compatibilidade.
    if tipo == ALUNO:
        return 7
    elif tipo == PROFESSOR:
        return 15
    return 0


def multa_por_dia(tipo):
    if tipo == ALUNO:
        return 1.00
    elif tipo == PROFESSOR:
        return 0.50
    return 0.0


def nome_tipo(tipo):
    return "Aluno" if tipo == ALUNO else "Professor"


# ============================================================================
#  FUNCOES DE BUSCA
#  Retornam o dicionario encontrado ou None (equivale ao -1 da versao em C).
# ============================================================================

def buscar_livro(livros, codigo):
    for livro in livros:                    # [CONCEITO] laco for sobre lista
        if livro["codigo"] == codigo:
            return livro
    return None


def buscar_usuario(usuarios, codigo):
    for usuario in usuarios:
        if usuario["codigo"] == codigo:
            return usuario
    return None


# ============================================================================
#  EXIBICAO
# ============================================================================

def exibir_cabecalho_livros():
    print(f"{'Cod':<6} {'Titulo':<30} {'Autor':<20} {'Ano':<6} Status")
    print("-" * 78)


def exibir_livro(livro, usuarios):
    if livro["cod_usuario"] == 0:
        status = "Disponivel"
    else:
        usuario = buscar_usuario(usuarios, livro["cod_usuario"])
        if usuario is not None:
            status = "Emprestado a " + usuario["nome"]
        else:
            status = f"Emprestado (usuario {livro['cod_usuario']})"
    print(f"{livro['codigo']:<6} {livro['titulo']:<30.30} {livro['autor']:<20.20} "
          f"{livro['ano']:<6} {status}")


def listar_livros(livros, usuarios):
    if len(livros) == 0:
        print("Nenhum livro cadastrado.")
        return
    exibir_cabecalho_livros()
    for livro in livros:
        exibir_livro(livro, usuarios)


def listar_usuarios(usuarios):
    if len(usuarios) == 0:
        print("Nenhum usuario cadastrado.")
        return
    print(f"{'Cod':<6} {'Nome':<30} {'Tipo':<12} {'Prazo':<8} Multa/dia")
    print("-" * 78)
    for u in usuarios:
        print(f"{u['codigo']:<6} {u['nome']:<30.30} {nome_tipo(u['tipo']):<12} "
              f"{prazo_emprestimo(u['tipo']):<8} R$ {multa_por_dia(u['tipo']):.2f}")


# ============================================================================
#  OPERACOES DO SISTEMA
# ============================================================================

def cadastrar_livro(livros):
    """[CONCEITO] Passagem de parametro: a lista 'livros' e um objeto MUTAVEL,
    entao o append() feito aqui altera a lista original de main(), comportamento
    semelhante a passagem por referencia (ponteiro) da versao em C."""
    # [CONCEITO] Registro representado por dicionario
    novo = {
        "codigo": ler_inteiro("Codigo: "),
        "titulo": ler_texto("Titulo: "),
        "autor": ler_texto("Autor: "),
        "ano": ler_inteiro("Ano: "),
        "cod_usuario": 0,          # 0 = disponivel
    }

    if buscar_livro(livros, novo["codigo"]) is not None:
        print("Erro: ja existe um livro com esse codigo.")
        return

    livros.append(novo)
    print("Livro cadastrado com sucesso!")


def cadastrar_usuario(usuarios):
    novo = {
        "codigo": ler_inteiro("Codigo: "),
        "nome": ler_texto("Nome: "),
        "tipo": ler_inteiro("Tipo (1-Aluno, 2-Professor): "),
    }

    if novo["tipo"] not in (ALUNO, PROFESSOR):
        print("Erro: tipo de usuario invalido.")
        return
    if buscar_usuario(usuarios, novo["codigo"]) is not None:
        print("Erro: ja existe um usuario com esse codigo.")
        return

    usuarios.append(novo)
    print("Usuario cadastrado com sucesso!")


def buscar_livro_menu(livros, usuarios):
    opcao = ler_inteiro("Buscar por (1-Codigo, 2-Titulo): ")

    if opcao == 1:
        livro = buscar_livro(livros, ler_inteiro("Codigo: "))
        if livro is None:
            print("Livro nao encontrado.")
        else:
            exibir_cabecalho_livros()
            exibir_livro(livro, usuarios)
    elif opcao == 2:
        trecho = ler_texto("Titulo (ou parte dele): ").lower()
        encontrados = [l for l in livros if trecho in l["titulo"].lower()]
        if len(encontrados) == 0:
            print("Livro nao encontrado.")
        else:
            exibir_cabecalho_livros()
            for livro in encontrados:
                exibir_livro(livro, usuarios)
    else:
        print("Opcao invalida.")


def emprestar_livro(livros, usuarios):
    cod_livro = ler_inteiro("Codigo do livro: ")
    cod_usuario = ler_inteiro("Codigo do usuario: ")

    livro = buscar_livro(livros, cod_livro)
    if livro is None:
        print("Livro nao encontrado.")
        return
    usuario = buscar_usuario(usuarios, cod_usuario)
    if usuario is None:
        print("Usuario nao encontrado.")
        return
    if livro["cod_usuario"] != 0:
        print("Erro: o livro ja esta emprestado.")
        return

    livro["cod_usuario"] = cod_usuario
    print(f"Emprestimo realizado! '{livro['titulo']}' emprestado a {usuario['nome']} "
          f"({nome_tipo(usuario['tipo'])}). Prazo: {prazo_emprestimo(usuario['tipo'])} dias.")


def calcular_multa(tipo, dias):
    """Calcula o atraso e a multa.

    [CONCEITO] Uma funcao pode retornar mais de um valor (aqui, uma tupla).
    Em C seria necessario usar ponteiros ou uma struct para isso.
    """
    prazo = prazo_emprestimo(tipo)
    atraso = dias - prazo if dias > prazo else 0
    multa = atraso * multa_por_dia(tipo)
    return atraso, multa


def devolver_livro(livros, usuarios):
    cod_livro = ler_inteiro("Codigo do livro: ")

    livro = buscar_livro(livros, cod_livro)
    if livro is None:
        print("Livro nao encontrado.")
        return
    if livro["cod_usuario"] == 0:
        print("Erro: o livro nao esta emprestado.")
        return

    dias = ler_inteiro("Quantos dias o livro ficou emprestado? ")
    if dias < 0:
        print("Erro: numero de dias invalido.")
        return

    usuario = buscar_usuario(usuarios, livro["cod_usuario"])
    if usuario is None:
        print("Usuario do emprestimo nao encontrado.")
        return

    atraso, multa = calcular_multa(usuario["tipo"], dias)   # desempacotamento da tupla
    livro["cod_usuario"] = 0

    print(f"Livro '{livro['titulo']}' devolvido por {usuario['nome']}.")
    if atraso > 0:
        print(f"Atraso de {atraso} dia(s). Multa: R$ {multa:.2f}")
    else:
        print("Devolucao no prazo. Sem multa.")


# ============================================================================
#  PERSISTENCIA EM ARQUIVO TEXTO (campos separados por '|')
# ============================================================================

def salvar_dados(livros, usuarios):
    # [CONCEITO] 'with' fecha o arquivo automaticamente (substitui o fclose do C)
    with open(ARQ_LIVROS, "w", encoding="utf-8") as f:
        for l in livros:
            f.write(f"{l['codigo']}|{l['titulo']}|{l['autor']}|{l['ano']}|{l['cod_usuario']}\n")

    with open(ARQ_USUARIOS, "w", encoding="utf-8") as f:
        for u in usuarios:
            f.write(f"{u['codigo']}|{u['nome']}|{u['tipo']}\n")

    print(f"Dados salvos em {ARQ_LIVROS} e {ARQ_USUARIOS}.")


def carregar_dados():
    """Le os arquivos e devolve duas listas: (livros, usuarios)."""
    livros = []
    usuarios = []

    if os.path.exists(ARQ_LIVROS):
        with open(ARQ_LIVROS, "r", encoding="utf-8") as f:
            for linha in f:
                campos = linha.rstrip("\n").split("|")
                if len(campos) == 5:
                    livros.append({
                        "codigo": int(campos[0]),
                        "titulo": campos[1],
                        "autor": campos[2],
                        "ano": int(campos[3]),
                        "cod_usuario": int(campos[4]),
                    })

    if os.path.exists(ARQ_USUARIOS):
        with open(ARQ_USUARIOS, "r", encoding="utf-8") as f:
            for linha in f:
                campos = linha.rstrip("\n").split("|")
                if len(campos) == 3:
                    usuarios.append({
                        "codigo": int(campos[0]),
                        "nome": campos[1],
                        "tipo": int(campos[2]),
                    })

    if livros or usuarios:
        print(f"Dados carregados: {len(livros)} livro(s) e {len(usuarios)} usuario(s).")
    return livros, usuarios


# ============================================================================
#  MENU E PROGRAMA PRINCIPAL
# ============================================================================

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


def main():
    livros, usuarios = carregar_dados()
    opcao = -1

    while opcao != 0:                       # [CONCEITO] laco while
        exibir_menu()
        opcao = ler_inteiro("Opcao: ")

        if opcao == 1:
            cadastrar_livro(livros)
        elif opcao == 2:
            cadastrar_usuario(usuarios)
        elif opcao == 3:
            listar_livros(livros, usuarios)
        elif opcao == 4:
            buscar_livro_menu(livros, usuarios)
        elif opcao == 5:
            emprestar_livro(livros, usuarios)
        elif opcao == 6:
            devolver_livro(livros, usuarios)
        elif opcao == 7:
            listar_usuarios(usuarios)
        elif opcao == 8:
            salvar_dados(livros, usuarios)
        elif opcao == 0:
            salvar_dados(livros, usuarios)
            print("Encerrando o sistema. Ate logo!")
        else:
            print("Opcao invalida.")


# Garante que main() so executa quando o arquivo e rodado diretamente
if __name__ == "__main__":
    main()
