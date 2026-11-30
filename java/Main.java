import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        Biblioteca biblioteca = new Biblioteca();
        int opcao = 0;

        while (opcao != 5) {
            System.out.println("\n=== MENU BIBLIOTECA ===");
            System.out.println("1 - Cadastrar livro");
            System.out.println("2 - Listar livros");
            System.out.println("3 - Buscar livros");
            System.out.println("4 - Excluir livro");
            System.out.println("5 - Sair");

            opcao = lerInteiroValido(scanner, "Escolha uma opção: ");

            switch (opcao) {
                case 1:
                    cadastrarLivro(scanner, biblioteca);
                    break;

                case 2:
                    biblioteca.listarLivros();
                    break;

                case 3:
                    System.out.println("\nComo deseja buscar?");
                    System.out.println("1 - Buscar por ID");
                    System.out.println("2 - Buscar por Título");
                    int tipoBusca = lerInteiroValido(scanner, "Escolha: ");

                    if (tipoBusca == 1) {
                        int idBusca = lerInteiroValido(scanner, "Digite o ID do livro: ");
                        biblioteca.buscarLivroPorId(idBusca);
                    } else if (tipoBusca == 2) {
                        String tituloBusca = lerTextoValido(scanner, "Digite o título (ou parte dele): ");
                        biblioteca.buscarLivroPorTitulo(tituloBusca);
                    } else {
                        System.out.println("Opção de busca inválida.");
                    }
                    break;

                case 4:
                    excluirLivro(scanner, biblioteca);
                    break;

                case 5:
                    System.out.println("Encerrando o programa. Até logo!");
                    break;

                default:
                    System.out.println("Opção inválida! Tente novamente.");
            }
        }

        scanner.close();
    }

    // Cadastro: qualquer erro de duplicidade reinicia o processo desde o ID
    private static void cadastrarLivro(Scanner scanner, Biblioteca biblioteca) {
        while (true) {
            int id = lerIdValido(scanner, "Digite o ID do livro (mínimo 3 dígitos, ex.: 123): ");
            if (biblioteca.idJaExiste(id)) {
                System.out.println("Opção inválida! Já existe um livro com o ID " + id + ". Digite outro valor.\n");
                continue;
            }

            String titulo = lerTextoValido(scanner, "Digite o título do livro: ");
            String autor = lerTextoValido(scanner, "Digite o autor do livro: ");
            int ano = lerInteiroValido(scanner, "Digite o ano de publicação: ");

            String versao = null;
            if (biblioteca.tituloEAutorJaExistem(titulo, autor)) {
                System.out.println("\nJá existe um livro com esse título e autor. Informe a versão do livro.");
                versao = lerVersaoValida(scanner);
            }

            if (biblioteca.livroIdenticoJaExiste(titulo, autor, ano, versao)) {
                System.out.println("Opção inválida! Já existe um livro com esse mesmo título, autor, ano e versão. Refaça o cadastro desde o ID.\n");
                continue;
            }

            biblioteca.cadastrarLivro(new Livro(id, titulo, autor, ano, versao));
            return;
        }
    }

    // Lê um ID com no mínimo 3 dígitos numéricos (apenas números, sem zero à esquerda)
    private static int lerIdValido(Scanner scanner, String mensagem) {
        while (true) {
            String entrada = lerTextoValido(scanner, mensagem);

            if (!entrada.matches("\\d+")) {
                System.out.println("ID inválido! Digite apenas números.");
                continue;
            }
            if (entrada.length() < 3) {
                System.out.println("ID inválido! O ID deve ter no mínimo 3 dígitos (ex.: 123).");
                continue;
            }
            if (entrada.startsWith("0")) {
                System.out.println("ID inválido! O ID não pode começar com zero.");
                continue;
            }

            try {
                return Integer.parseInt(entrada);
            } catch (NumberFormatException e) {
                System.out.println("ID inválido! Número muito grande.");
            }
        }
    }

    // Lê a versão. Aceita só o número ("2") ou com o símbolo ("2º", "2°").
    // Sempre devolve a versão na forma ordinal ("2º").
    private static String lerVersaoValida(Scanner scanner) {
        while (true) {
            String entrada = lerTextoValido(scanner, "Digite a versão (ex.: 1, 2, 3): ");

            // número, opcionalmente seguido de até 2 caracteres não numéricos (º, °, etc.)
            if (!entrada.matches("\\d+\\s*[^\\d\\s]{0,2}")) {
                System.out.println("Opção inválida! Digite apenas o número da versão (ex.: 2).");
                continue;
            }

            int numero;
            try {
                numero = Integer.parseInt(entrada.replaceAll("\\D", ""));
            } catch (NumberFormatException e) {
                System.out.println("Opção inválida! Número de versão muito grande.");
                continue;
            }

            if (numero < 1) {
                System.out.println("Opção inválida! A versão deve ser 1 ou maior.");
                continue;
            }

            return numero + "\u00ba"; // "º" escrito como código Unicode para evitar problemas de codificação
        }
    }

    private static void excluirLivro(Scanner scanner, Biblioteca biblioteca) {
        System.out.println("\nComo deseja excluir?");
        System.out.println("1 - Excluir por ID");
        System.out.println("2 - Excluir por Título");
        System.out.println("3 - Excluir por Autor");
        int tipo = lerInteiroValido(scanner, "Escolha: ");

        if (tipo == 1) {
            int id = lerInteiroValido(scanner, "Digite o ID do livro a ser excluído: ");
            biblioteca.excluirLivro(id);
            return;
        }

        List<Livro> resultados;
        if (tipo == 2) {
            String titulo = lerTextoValido(scanner, "Digite o título (ou parte dele): ");
            resultados = biblioteca.filtrarPorTitulo(titulo);
        } else if (tipo == 3) {
            String autor = lerTextoValido(scanner, "Digite o autor (ou parte dele): ");
            resultados = biblioteca.filtrarPorAutor(autor);
        } else {
            System.out.println("Opção de exclusão inválida.");
            return;
        }

        if (resultados.isEmpty()) {
            System.out.println("Nenhum livro encontrado.");
            return;
        }

        System.out.println("\n--- Livros encontrados ---");
        for (Livro livro : resultados) {
            System.out.println(livro);
        }

        if (resultados.size() == 1) {
            String resposta = lerTextoValido(scanner, "Deseja excluir este livro? (S/N): ");
            if (resposta.equalsIgnoreCase("S")) {
                biblioteca.excluirLivro(resultados.get(0).getId());
            } else {
                System.out.println("Exclusão cancelada.");
            }
            return;
        }

        // Mais de um resultado: o usuário escolhe quais excluir
        List<Integer> idsEscolhidos = lerIdsParaExcluir(scanner, resultados);
        if (idsEscolhidos.isEmpty()) {
            System.out.println("Exclusão cancelada.");
            return;
        }
        for (int id : idsEscolhidos) {
            biblioteca.excluirLivro(id);
        }
    }

    // Lê os IDs a excluir (separados por vírgula), "TODOS" ou "C" para cancelar.
    // Só aceita IDs que estejam na lista de resultados.
    private static List<Integer> lerIdsParaExcluir(Scanner scanner, List<Livro> resultados) {
        while (true) {
            String entrada = lerTextoValido(scanner,
                    "Digite o(s) ID(s) a excluir separados por vírgula, TODOS para excluir todos ou C para cancelar: ");

            if (entrada.equalsIgnoreCase("C")) {
                return new ArrayList<>();
            }

            List<Integer> ids = new ArrayList<>();
            if (entrada.equalsIgnoreCase("TODOS")) {
                for (Livro livro : resultados) {
                    ids.add(livro.getId());
                }
                return ids;
            }

            boolean valido = true;
            for (String parte : entrada.split(",")) {
                try {
                    int id = Integer.parseInt(parte.trim());
                    boolean naLista = false;
                    for (Livro livro : resultados) {
                        if (livro.getId() == id) {
                            naLista = true;
                            break;
                        }
                    }
                    if (!naLista) {
                        System.out.println("O ID " + id + " não está entre os livros encontrados.");
                        valido = false;
                        break;
                    }
                    if (!ids.contains(id)) {
                        ids.add(id);
                    }
                } catch (NumberFormatException e) {
                    System.out.println("Entrada inválida: \"" + parte.trim() + "\". Use apenas números separados por vírgula.");
                    valido = false;
                    break;
                }
            }

            if (valido) {
                return ids;
            }
        }
    }

    public static String lerTextoValido(Scanner scanner, String mensagem) {
        String entrada = "";
        while (entrada.isEmpty()) {
            System.out.print(mensagem);
            entrada = scanner.nextLine().trim();
            if (entrada.isEmpty()) {
                System.out.println("Campo obrigatório! Por favor, insira um valor válido.");
            }
        }
        return entrada;
    }

    public static int lerInteiroValido(Scanner scanner, String mensagem) {
        while (true) {
            System.out.print(mensagem);
            String entrada = scanner.nextLine().trim();

            if (entrada.isEmpty()) {
                System.out.println("Campo obrigatório! Por favor, insira um valor válido.");
                continue;
            }

            try {
                return Integer.parseInt(entrada);
            } catch (NumberFormatException e) {
                System.out.println("Valor inválido! Por favor, digite apenas números inteiros.");
            }
        }
    }
}


/*public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        Biblioteca biblioteca = new Biblioteca();
        int opcao = 0;

        while (opcao != 5) {
            System.out.println("\n=== MENU BIBLIOTECA ===");
            System.out.println("1 - Cadastrar livro");
            System.out.println("2 - Listar livros");
            System.out.println("3 - Buscar livros");
            System.out.println("4 - Excluir livro");
            System.out.println("5 - Sair");

            opcao = lerInteiroValido(scanner, "Escolha uma opção: ");

            switch (opcao) {
                case 1:
                    int id;
                    while (true) {
                        id = lerInteiroValido(scanner, "Digite o ID do livro (número): ");
                        if (biblioteca.idJaExiste(id)) {
                            System.out.println("Opção inválida! Já existe um livro com o ID " + id + ". Digite outro valor.\n");
                        } else {
                            break;
                        }
                    }
                    String titulo = lerTextoValido(scanner, "Digite o título do livro: ");
                    String autor = lerTextoValido(scanner, "Digite o autor do livro: ");
                    int ano = lerInteiroValido(scanner, "Digite o ano de publicação: ");

                    biblioteca.cadastrarLivro(new Livro(id, titulo, autor, ano));
                    break;

                case 2:
                    biblioteca.listarLivros();
                    break;

                case 3:
                    System.out.println("\nComo deseja buscar?");
                    System.out.println("1 - Buscar por ID");
                    System.out.println("2 - Buscar por Título");
                    int tipoBusca = lerInteiroValido(scanner, "Escolha: ");

                    if (tipoBusca == 1) {
                        int idBusca = lerInteiroValido(scanner, "Digite o ID do livro: ");
                        biblioteca.buscarLivroPorId(idBusca);
                    } else if (tipoBusca == 2) {
                        String tituloBusca = lerTextoValido(scanner, "Digite o título (ou parte dele): ");
                        biblioteca.buscarLivroPorTitulo(tituloBusca);
                    } else {
                        System.out.println("Opção de busca inválida.");
                    }
                    break;

                case 4:
                    int idExcluir = lerInteiroValido(scanner, "Digite o ID do livro a ser excluído: ");
                    biblioteca.excluirLivro(idExcluir);
                    break;

                case 5:
                    System.out.println("Encerrando o programa. Até logo!");
                    break;

                default:
                    System.out.println("Opção inválida! Tente novamente.");
            }
        }

        scanner.close();
    }

    public static String lerTextoValido(Scanner scanner, String mensagem) {
        String entrada = "";
        while (entrada.isEmpty()) {
            System.out.print(mensagem);
            entrada = scanner.nextLine().trim();
            if (entrada.isEmpty()) {
                System.out.println("Campo obrigatório! Por favor, insira um valor válido.");
            }
        }
        return entrada;
    }

    public static int lerInteiroValido(Scanner scanner, String mensagem) {
        while (true) {
            System.out.print(mensagem);
            String entrada = scanner.nextLine().trim();

            if (entrada.isEmpty()) {
                System.out.println("Campo obrigatório! Por favor, insira um valor válido.");
                continue;
            }

            try {
                return Integer.parseInt(entrada);
            } catch (NumberFormatException e) {
                System.out.println("Valor inválido! Por favor, digite apenas números inteiros.");
            }
        }
    }
}*/