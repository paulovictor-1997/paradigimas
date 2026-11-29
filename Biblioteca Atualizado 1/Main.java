import java.util.Scanner;



public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        Biblioteca biblioteca = new Biblioteca();
        int opcao = 0;

        while (opcao != 4) {
            System.out.println("\n=== MENU BIBLIOTECA ===");
            System.out.println("1 - Cadastrar livro");
            System.out.println("2 - Listar livros");
            System.out.println("3 - Buscar livros");
            System.out.println("4 - Sair");

            opcao = lerInteiroValido(scanner, "Escolha uma opção: ");

            switch (opcao) {
                case 1:
                    Livro novoLivro;
                    while (true) {
                        int id = lerInteiroValido(scanner, "Digite o ID do livro (número): ");
                        String titulo = lerTextoValido(scanner, "Digite o título do livro: ");
                        String autor = lerTextoValido(scanner, "Digite o autor do livro: ");
                        int ano = lerInteiroValido(scanner, "Digite o ano de publicação: ");

                        novoLivro = new Livro(id, titulo, autor, ano);

                        if (biblioteca.livroJaExiste(novoLivro)) {
                            System.out.println("Erro: Já existe um livro cadastrado com exatamente esses mesmos dados! Insira valores diferentes.\n");
                        } else {
                            break; 
                        }
                    }
                    biblioteca.cadastrarLivro(novoLivro);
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
}







/*
public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        Biblioteca biblioteca = new Biblioteca();
        int opcao = 0;

        while (opcao != 4) {
            System.out.println("\n=== MENU BIBLIOTECA ===");
            System.out.println("1 - Cadastrar livro");
            System.out.println("2 - Listar livros");
            System.out.println("3 - Buscar livros");
            System.out.println("4 - Sair");
            System.out.print("Escolha uma opção: ");

            if (scanner.hasNextInt()) {
                opcao = scanner.nextInt();
                scanner.nextLine(); 
            } else {
                System.out.println("Por favor, digite um número válido.");
                scanner.nextLine();
                continue;
            }

            switch (opcao) {
                case 1:
                    System.out.print("Digite o ID do livro (número): ");
                    int id = scanner.nextInt();
                    scanner.nextLine(); // Limpa o buffer

                    System.out.print("Digite o título do livro: ");
                    String titulo = scanner.nextLine();

                    System.out.print("Digite o autor do livro: ");
                    String autor = scanner.nextLine();

                    System.out.print("Digite o ano de publicação: ");
                    int ano = scanner.nextInt();
                    scanner.nextLine(); // Limpa o buffer

                    Livro novoLivro = new Livro(id, titulo, autor, ano);
                    biblioteca.cadastrarLivro(novoLivro);
                    break;

                case 2:
                    biblioteca.listarLivros();
                    break;

                case 3:
                    System.out.println("\nComo deseja buscar?");
                    System.out.println("1 - Buscar por ID");
                    System.out.println("2 - Buscar por Título");
                    System.out.print("Escolha: ");
                    int tipoBusca = scanner.nextInt();
                    scanner.nextLine(); // Limpa o buffer

                    if (tipoBusca == 1) {
                        System.out.print("Digite o ID do livro: ");
                        int idBusca = scanner.nextInt();
                        scanner.nextLine();
                        biblioteca.buscarLivroPorId(idBusca);
                    } else if (tipoBusca == 2) {
                        System.out.print("Digite o título (ou parte dele): ");
                        String tituloBusca = scanner.nextLine();
                        biblioteca.buscarLivroPorTitulo(tituloBusca);
                    } else {
                        System.out.println("Opção de busca inválida.");
                    }
                    break;

                case 4:
                    System.out.println("Encerrando o programa. Até logo!");
                    break;

                default:
                    System.out.println("Opção inválida! Tente novamente.");
            }
        }

        scanner.close();
    }
}
*/