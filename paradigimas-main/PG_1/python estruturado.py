
import os
import re

ARQUIVO = "livros.txt"
SEPARADOR = "\t"


# ------------------------- PERSISTÊNCIA -------------------------
def carregar_livros():
    """Lê o arquivo e devolve a lista de livros (vazia se o arquivo não existir)."""
    livros = []
    if not os.path.exists(ARQUIVO):
        return livros
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                campos = linha.rstrip("\r\n").split(SEPARADOR)
                if len(campos) < 5:
                    continue  # linha vazia ou incompleta
                try:
                    livros.append({"id": int(campos[0]), "titulo": campos[1],
                                   "autor": campos[2], "ano": int(campos[3]),
                                   "versao": campos[4] or None})
                except ValueError:
                    pass  # id ou ano inválido: ignora a linha
    except OSError as erro:
        print(f"Erro ao ler o arquivo de livros: {erro}")
    if livros:
        print(f"{len(livros)} livro(s) carregado(s) do arquivo {ARQUIVO}.")
    return livros


def limpar_texto(texto):  # evita que tab/quebra de linha quebre o formato do arquivo
    return texto.replace("\t", " ").replace("\n", " ").replace("\r", " ")


def salvar_livros(livros):
    """Grava todos os livros da lista no arquivo."""
    try:
        with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
            for livro in livros:
                campos = [str(livro["id"]), limpar_texto(livro["titulo"]),
                          limpar_texto(livro["autor"]), str(livro["ano"]),
                          livro["versao"] or ""]
                arquivo.write(SEPARADOR.join(campos) + "\n")
    except OSError as erro:
        print(f"Erro ao salvar o arquivo de livros: {erro}")


# ----------------------- OPERAÇÕES NA LISTA -----------------------
def formatar_livro(livro):
    """Devolve o texto do livro para exibir na tela."""
    texto = (f"ID: {livro['id']} | Título: {livro['titulo']} | "
             f"Autor: {livro['autor']} | Ano: {livro['ano']}")
    if livro["versao"] is not None:
        texto += f" | Versão: {livro['versao']}"
    return texto


def id_ja_existe(livros, id_livro):
    return any(livro["id"] == id_livro for livro in livros)


def titulo_e_autor_ja_existem(livros, titulo, autor):
    """Compara título e autor ignorando maiúsculas/minúsculas."""
    return any(livro["titulo"].lower() == titulo.lower()
               and livro["autor"].lower() == autor.lower() for livro in livros)


def livro_identico_ja_existe(livros, titulo, autor, ano, versao):
    """Compara título, autor, ano e versão (sem versão é tratado como "1º")."""
    versao = versao or "1º"
    return any(livro["titulo"].lower() == titulo.lower()
               and livro["autor"].lower() == autor.lower()
               and livro["ano"] == ano
               and (livro["versao"] or "1º") == versao for livro in livros)


def filtrar(livros, campo, termo):
    """Devolve os livros cujo campo ("titulo" ou "autor") contém o termo."""
    return [livro for livro in livros if termo.lower() in livro[campo].lower()]


def excluir_por_id(livros, id_livro):
    """Remove o livro do ID informado e salva o arquivo."""
    for livro in livros:
        if livro["id"] == id_livro:
            livros.remove(livro)
            salvar_livros(livros)
            print(f"Livro excluído com sucesso: {formatar_livro(livro)}")
            return
    print(f"Nenhum livro encontrado com o ID: {id_livro}")


# ------------------- LEITURA E VALIDAÇÃO DE ENTRADAS -------------------
def ler_texto_valido(mensagem):
    while True:
        entrada = input(mensagem).strip()
        if entrada:
            return entrada
        print("Campo obrigatório! Por favor, insira um valor válido.")


def ler_inteiro_valido(mensagem):
    while True:
        try:
            return int(ler_texto_valido(mensagem))
        except ValueError:
            print("Valor inválido! Por favor, digite apenas números inteiros.")


def ler_id_valido(mensagem):
    """Lê um ID: só dígitos, no mínimo 3 e sem zero à esquerda."""
    while True:
        entrada = ler_texto_valido(mensagem)
        if not entrada.isdigit():
            print("ID inválido! Digite apenas números.")
        elif len(entrada) < 3:
            print("ID inválido! O ID deve ter no mínimo 3 dígitos (ex.: 123).")
        elif entrada.startswith("0"):
            print("ID inválido! O ID não pode começar com zero.")
        else:
            return int(entrada)


def ler_versao_valida():
    """Aceita "2", "2º" ou "2°" e sempre devolve na forma ordinal ("2º")."""
    while True:
        entrada = ler_texto_valido("Digite a versão (ex.: 1, 2, 3): ")
        # número, opcionalmente seguido de até 2 caracteres não numéricos (º, °...)
        if not re.fullmatch(r"\d+\s*[^\d\s]{0,2}", entrada):
            print("Opção inválida! Digite apenas o número da versão (ex.: 2).")
            continue
        numero = int(re.sub(r"\D", "", entrada))
        if numero < 1:
            print("Opção inválida! A versão deve ser 1 ou maior.")
            continue
        return f"{numero}º"


def ler_ids_para_excluir(resultados):
    """Lê IDs separados por vírgula, TODOS ou C (cancelar). Devolve a lista de IDs."""
    disponiveis = [livro["id"] for livro in resultados]
    while True:
        entrada = ler_texto_valido("Digite o(s) ID(s) a excluir separados por vírgula, "
                                   "TODOS para excluir todos ou C para cancelar: ")
        if entrada.upper() == "C":
            return []
        if entrada.upper() == "TODOS":
            return disponiveis

        escolhidos = []
        for parte in entrada.split(","):
            parte = parte.strip()
            if not parte.isdigit():
                print(f'Entrada inválida: "{parte}". Use apenas números separados por vírgula.')
                break
            if int(parte) not in disponiveis:
                print(f"O ID {parte} não está entre os livros encontrados.")
                break
            if int(parte) not in escolhidos:
                escolhidos.append(int(parte))
        else:  # o else do for só executa se não houve break (tudo válido)
            return escolhidos


# ----------------------------- TELAS -----------------------------
def tela_cadastrar(livros):
    """Qualquer erro de duplicidade reinicia o cadastro desde o ID."""
    while True:
        id_livro = ler_id_valido("Digite o ID do livro (mínimo 3 dígitos, ex.: 123): ")
        if id_ja_existe(livros, id_livro):
            print(f"Opção inválida! Já existe um livro com o ID {id_livro}. Digite outro valor.\n")
            continue

        titulo = ler_texto_valido("Digite o título do livro: ")
        autor = ler_texto_valido("Digite o autor do livro: ")
        ano = ler_inteiro_valido("Digite o ano de publicação: ")

        versao = None
        if titulo_e_autor_ja_existem(livros, titulo, autor):
            print("\nJá existe um livro com esse título e autor. Informe a versão do livro.")
            versao = ler_versao_valida()

        if livro_identico_ja_existe(livros, titulo, autor, ano, versao):
            print("Opção inválida! Já existe um livro com esse mesmo título, autor, "
                  "ano e versão. Refaça o cadastro desde o ID.\n")
            continue

        livros.append({"id": id_livro, "titulo": titulo, "autor": autor,
                       "ano": ano, "versao": versao})
        salvar_livros(livros)
        print("Livro cadastrado com sucesso!")
        return


def tela_listar(livros):
    if not livros:
        print("Nenhum livro cadastrado na biblioteca.")
    else:
        print("\n--- Lista de Livros ---")
        for livro in livros:
            print(formatar_livro(livro))


def tela_buscar(livros):
    print("\nComo deseja buscar?\n1 - Buscar por ID\n2 - Buscar por Título")
    tipo = ler_inteiro_valido("Escolha: ")

    if tipo == 1:
        id_busca = ler_inteiro_valido("Digite o ID do livro: ")
        resultados = [livro for livro in livros if livro["id"] == id_busca]
        mensagem = f"Nenhum livro encontrado com o ID: {id_busca}"
        titulo_tela = "ID"
    elif tipo == 2:
        termo = ler_texto_valido("Digite o título (ou parte dele): ")
        resultados = filtrar(livros, "titulo", termo)
        mensagem = f"Nenhum livro encontrado com o título: {termo}"
        titulo_tela = "Título"
    else:
        print("Opção de busca inválida.")
        return

    print(f"\n--- Resultado da Busca por {titulo_tela} ---")
    if not resultados:
        print(mensagem)
    for livro in resultados:
        print(formatar_livro(livro))


def tela_excluir(livros):
    print("\nComo deseja excluir?\n1 - Excluir por ID\n2 - Excluir por Título\n3 - Excluir por Autor")
    tipo = ler_inteiro_valido("Escolha: ")

    if tipo == 1:
        excluir_por_id(livros, ler_inteiro_valido("Digite o ID do livro a ser excluído: "))
        return
    if tipo == 2:
        resultados = filtrar(livros, "titulo", ler_texto_valido("Digite o título (ou parte dele): "))
    elif tipo == 3:
        resultados = filtrar(livros, "autor", ler_texto_valido("Digite o autor (ou parte dele): "))
    else:
        print("Opção de exclusão inválida.")
        return

    if not resultados:
        print("Nenhum livro encontrado.")
        return

    print("\n--- Livros encontrados ---")
    for livro in resultados:
        print(formatar_livro(livro))

    if len(resultados) == 1:  # um único resultado: basta confirmar
        if ler_texto_valido("Deseja excluir este livro? (S/N): ").upper() == "S":
            excluir_por_id(livros, resultados[0]["id"])
        else:
            print("Exclusão cancelada.")
        return

    ids_escolhidos = ler_ids_para_excluir(resultados)  # vários: usuário escolhe
    if not ids_escolhidos:
        print("Exclusão cancelada.")
    for id_livro in ids_escolhidos:
        excluir_por_id(livros, id_livro)


# ------------------------- PROGRAMA PRINCIPAL -------------------------
def main():
    livros = carregar_livros()
    opcao = 0
    while opcao != 5:
        print("\n=== MENU BIBLIOTECA ===\n1 - Cadastrar livro\n2 - Listar livros")
        print("3 - Buscar livros\n4 - Excluir livro\n5 - Sair")
        opcao = ler_inteiro_valido("Escolha uma opção: ")

        if opcao == 1:
            tela_cadastrar(livros)
        elif opcao == 2:
            tela_listar(livros)
        elif opcao == 3:
            tela_buscar(livros)
        elif opcao == 4:
            tela_excluir(livros)
        elif opcao == 5:
            print("Encerrando o programa. Até logo!")
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()