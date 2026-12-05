import re
from biblioteca import Biblioteca
from livro import Livro


def ler_texto_valido(mensagem):
    while True:
        entrada = input(mensagem).strip()
        if entrada:
            return entrada
        print("Campo obrigatório! Por favor, insira um valor válido.")


def ler_inteiro_valido(mensagem):
    while True:
        entrada = input(mensagem).strip()
        if not entrada:
            print("Campo obrigatório! Por favor, insira um valor válido.")
            continue

        try:
            return int(entrada)
        except ValueError:
            print("Valor inválido! Por favor, digite apenas números inteiros.")


# Lê um ID com no mínimo 3 dígitos numéricos (apenas números, sem zero à esquerda)
def ler_id_valido(mensagem):
    while True:
        entrada = ler_texto_valido(mensagem)

        if not entrada.isdigit():
            print("ID inválido! Digite apenas números.")
            continue
        if len(entrada) < 3:
            print("ID inválido! O ID deve ter no mínimo 3 dígitos (ex.: 123).")
            continue
        if entrada.startswith("0"):
            print("ID inválido! O ID não pode começar com zero.")
            continue

        return int(entrada)


# Lê a versão. Aceita só o número ("2") ou com o símbolo ("2º", "2°").
# Sempre devolve a versão na forma ordinal ("2º").
def ler_versao_valida():
    while True:
        entrada = ler_texto_valido("Digite a versão (ex.: 1, 2, 3): ")

        # número, opcionalmente seguido de até 2 caracteres não numéricos (º, °, etc.)
        if not re.fullmatch(r"\d+\s*[^\d\s]{0,2}", entrada):
            print("Opção inválida! Digite apenas o número da versão (ex.: 2).")
            continue

        apenas_numeros = re.sub(r"\D", "", entrada)
        numero = int(apenas_numeros)

        if numero < 1:
            print("Opção inválida! A versão deve ser 1 ou maior.")
            continue

        return f"{numero}º"


# Cadastro: qualquer erro de duplicidade reinicia o processo desde o ID
def cadastrar_livro(biblioteca):
    while True:
        id_livro = ler_id_valido("Digite o ID do livro (mínimo 3 dígitos, ex.: 123): ")
        if biblioteca.id_ja_existe(id_livro):
            print(f"Opção inválida! Já existe um livro com o ID {id_livro}. Digite outro valor.\n")
            continue

        titulo = ler_texto_valido("Digite o título do livro: ")
        autor = ler_texto_valido("Digite o autor do livro: ")
        ano = ler_inteiro_valido("Digite o ano de publicação: ")

        versao = None
        if biblioteca.titulo_e_autor_ja_existem(titulo, autor):
            print("\nJá existe um livro com esse título e autor. Informe a versão do livro.")
            versao = ler_versao_valida()

        if biblioteca.livro_identico_ja_existe(titulo, autor, ano, versao):
            print("Opção inválida! Já existe um livro com esse mesmo título, autor, ano e versão. Refaça o cadastro desde o ID.\n")
            continue

        biblioteca.cadastrar_livro(Livro(id_livro, titulo, autor, ano, versao))
        return


# Lê os IDs a excluir (separados por vírgula), "TODOS" ou "C" para cancelar.
# Só aceita IDs que estejam na lista de resultados.
def ler_ids_para_excluir(resultados):
    ids_disponiveis = [livro.id for livro in resultados]

    while True:
        entrada = ler_texto_valido(
            "Digite o(s) ID(s) a excluir separados por vírgula, TODOS para excluir todos ou C para cancelar: "
        )

        if entrada.upper() == "C":
            return []

        if entrada.upper() == "TODOS":
            return ids_disponiveis

        ids_escolhidos = []
        valido = True

        for parte in entrada.split(","):
            parte_limpa = parte.strip()
            try:
                id_digitado = int(parte_limpa)
                if id_digitado not in ids_disponiveis:
                    print(f"O ID {id_digitado} não está entre os livros encontrados.")
                    valido = False
                    break
                if id_digitado not in ids_escolhidos:
                    ids_escolhidos.append(id_digitado)
            except ValueError:
                print(f'Entrada inválida: "{parte_limpa}". Use apenas números separados por vírgula.')
                valido = False
                break

        if valido:
            return ids_escolhidos


def excluir_livro(biblioteca):
    print("\nComo deseja excluir?")
    print("1 - Excluir por ID")
    print("2 - Excluir por Título")
    print("3 - Excluir por Autor")
    tipo = ler_inteiro_valido("Escolha: ")

    if tipo == 1:
        id_livro = ler_inteiro_valido("Digite o ID do livro a ser excluído: ")
        biblioteca.excluir_livro(id_livro)
        return

    if tipo == 2:
        titulo = ler_texto_valido("Digite o título (ou parte dele): ")
        resultados = biblioteca.filtrar_por_titulo(titulo)
    elif tipo == 3:
        autor = ler_texto_valido("Digite o autor (ou parte dele): ")
        resultados = biblioteca.filtrar_por_autor(autor)
    else:
        print("Opção de exclusão inválida.")
        return

    if not resultados:
        print("Nenhum livro encontrado.")
        return

    print("\n--- Livros encontrados ---")
    for livro in resultados:
        print(livro)

    if len(resultados) == 1:
        resposta = ler_texto_valido("Deseja excluir este livro? (S/N): ")
        if resposta.upper() == "S":
            biblioteca.excluir_livro(resultados[0].id)
        else:
            print("Exclusão cancelada.")
        return

    # Mais de um resultado: o usuário escolhe quais excluir
    ids_escolhidos = ler_ids_para_excluir(resultados)
    if not ids_escolhidos:
        print("Exclusão cancelada.")
        return

    for id_livro in ids_escolhidos:
        biblioteca.excluir_livro(id_livro)


def main():
    biblioteca = Biblioteca()
    opcao = 0

    while opcao != 5:
        print("\n=== MENU BIBLIOTECA ===")
        print("1 - Cadastrar livro")
        print("2 - Listar livros")
        print("3 - Buscar livros")
        print("4 - Excluir livro")
        print("5 - Sair")

        opcao = ler_inteiro_valido("Escolha uma opção: ")

        if opcao == 1:
            cadastrar_livro(biblioteca)

        elif opcao == 2:
            biblioteca.listar_livros()

        elif opcao == 3:
            print("\nComo deseja buscar?")
            print("1 - Buscar por ID")
            print("2 - Buscar por Título")
            tipo_busca = ler_inteiro_valido("Escolha: ")

            if tipo_busca == 1:
                id_busca = ler_inteiro_valido("Digite o ID do livro: ")
                biblioteca.buscar_livro_por_id(id_busca)
            elif tipo_busca == 2:
                titulo_busca = ler_texto_valido("Digite o título (ou parte dele): ")
                biblioteca.buscar_livro_por_titulo(titulo_busca)
            else:
                print("Opção de busca inválida.")

        elif opcao == 4:
            excluir_livro(biblioteca)

        elif opcao == 5:
            print("Encerrando o programa. Até logo!")

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
