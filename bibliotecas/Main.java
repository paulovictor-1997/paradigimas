import java.io.IOException;
import java.util.List;
import java.util.Locale;
import java.util.Scanner;

/**
 * SISTEMA DE GERENCIAMENTO DE BIBLIOTECA
 * Paradigma: ORIENTADO A OBJETOS  |  Linguagem: Java
 *
 * Mesmo programa da versao em Python OO (biblioteca_oo.py).
 * Esta classe contem apenas a interface com o usuario (menu em modo texto);
 * as regras de negocio ficam nas demais classes.
 *
 * Compilacao:  javac *.java
 * Execucao:    java Main
 */
public class Main {

    private static final Scanner entrada = new Scanner(System.in);

    // ---------- entrada de dados ----------

    private static String lerTexto(String mensagem) {
        System.out.print(mensagem);
        if (!entrada.hasNextLine()) {
            System.out.println("\nEntrada encerrada.");
            System.exit(0);
        }
        return entrada.nextLine().trim().replace('|', '-');
    }

    private static int lerInteiro(String mensagem) {
        while (true) {
            try {
                return Integer.parseInt(lerTexto(mensagem));
            } catch (NumberFormatException e) {
                System.out.println("Valor invalido. Digite um numero inteiro.");
            }
        }
    }

    // ---------- exibicao ----------

    private static void exibirMenu() {
        System.out.println("\n===== SISTEMA DE BIBLIOTECA =====");
        System.out.println("1 - Cadastrar livro");
        System.out.println("2 - Cadastrar usuario");
        System.out.println("3 - Listar livros");
        System.out.println("4 - Buscar livro");
        System.out.println("5 - Emprestar livro");
        System.out.println("6 - Devolver livro");
        System.out.println("7 - Listar usuarios");
        System.out.println("8 - Salvar dados");
        System.out.println("0 - Sair");
    }

    private static void exibirLivros(Biblioteca b, List<Livro> livros) {
        System.out.println(String.format("%-6s %-30s %-20s %-6s %s", "Cod", "Titulo", "Autor", "Ano", "Status"));
        System.out.println("-".repeat(78));
        for (Livro l : livros) {
            System.out.println(String.format("%-6d %-30.30s %-20.20s %-6d %s",
                    l.getCodigo(), l.getTitulo(), l.getAutor(), l.getAno(), b.statusDoLivro(l)));
        }
    }

    // ---------- acoes do menu ----------

    private static void acaoCadastrarLivro(Biblioteca b) throws BibliotecaException {
        int codigo = lerInteiro("Codigo: ");
        String titulo = lerTexto("Titulo: ");
        String autor = lerTexto("Autor: ");
        int ano = lerInteiro("Ano: ");
        b.cadastrarLivro(new Livro(codigo, titulo, autor, ano));
        System.out.println("Livro cadastrado com sucesso!");
    }

    private static void acaoCadastrarUsuario(Biblioteca b) throws BibliotecaException {
        int codigo = lerInteiro("Codigo: ");
        String nome = lerTexto("Nome: ");
        int tipo = lerInteiro("Tipo (1-Aluno, 2-Professor): ");

        // POLIMORFISMO: a variavel e do tipo Usuario; o objeto e Aluno ou Professor
        Usuario usuario;
        if (tipo == 1) {
            usuario = new Aluno(codigo, nome);
        } else if (tipo == 2) {
            usuario = new Professor(codigo, nome);
        } else {
            throw new BibliotecaException("Erro: tipo de usuario invalido.");
        }

        b.cadastrarUsuario(usuario);
        System.out.println("Usuario cadastrado com sucesso!");
    }

    private static void acaoListarLivros(Biblioteca b) {
        List<Livro> livros = b.getLivros();
        if (livros.isEmpty()) {
            System.out.println("Nenhum livro cadastrado.");
        } else {
            exibirLivros(b, livros);
        }
    }

    private static void acaoBuscarLivro(Biblioteca b) throws BibliotecaException {
        int opcao = lerInteiro("Buscar por (1-Codigo, 2-Titulo): ");
        if (opcao == 1) {
            Livro livro = b.buscarLivro(lerInteiro("Codigo: "));
            exibirLivros(b, List.of(livro));
        } else if (opcao == 2) {
            List<Livro> encontrados = b.buscarLivrosPorTitulo(lerTexto("Titulo (ou parte dele): "));
            if (encontrados.isEmpty()) {
                throw new BibliotecaException("Livro nao encontrado.");
            }
            exibirLivros(b, encontrados);
        } else {
            System.out.println("Opcao invalida.");
        }
    }

    private static void acaoEmprestar(Biblioteca b) throws BibliotecaException {
        int codLivro = lerInteiro("Codigo do livro: ");
        int codUsuario = lerInteiro("Codigo do usuario: ");
        Emprestimo e = b.emprestarLivro(codLivro, codUsuario);
        System.out.println("Emprestimo realizado! '" + e.getLivro().getTitulo()
                + "' emprestado a " + e.getUsuario().getNome()
                + " (" + e.getUsuario().getNomeTipo() + "). Prazo: "
                + e.getUsuario().prazoEmprestimo() + " dias.");
    }

    private static void acaoDevolver(Biblioteca b) throws BibliotecaException {
        int codLivro = lerInteiro("Codigo do livro: ");
        b.buscarEmprestimoAtivo(codLivro);       // valida antes de perguntar os dias
        int dias = lerInteiro("Quantos dias o livro ficou emprestado? ");
        if (dias < 0) {
            throw new BibliotecaException("Erro: numero de dias invalido.");
        }

        Emprestimo e = b.devolverLivro(codLivro);
        int atraso = e.calcularAtraso(dias);
        System.out.println("Livro '" + e.getLivro().getTitulo() + "' devolvido por "
                + e.getUsuario().getNome() + ".");
        if (atraso > 0) {
            System.out.println(String.format("Atraso de %d dia(s). Multa: R$ %.2f",
                    atraso, e.calcularMulta(dias)));
        } else {
            System.out.println("Devolucao no prazo. Sem multa.");
        }
    }

    private static void acaoListarUsuarios(Biblioteca b) {
        List<Usuario> usuarios = b.getUsuarios();
        if (usuarios.isEmpty()) {
            System.out.println("Nenhum usuario cadastrado.");
            return;
        }
        System.out.println(String.format("%-6s %-30s %-12s %-8s %s", "Cod", "Nome", "Tipo", "Prazo", "Multa/dia"));
        System.out.println("-".repeat(78));
        for (Usuario u : usuarios) {
            // POLIMORFISMO: cada objeto responde conforme a sua propria classe
            System.out.println(String.format("%-6d %-30.30s %-12s %-8d R$ %.2f",
                    u.getCodigo(), u.getNome(), u.getNomeTipo(),
                    u.prazoEmprestimo(), u.calcularMulta(1)));
        }
    }

    // ---------- programa principal ----------

    public static void main(String[] args) {
        Locale.setDefault(Locale.US);            // ponto decimal, igual a C e Python

        Biblioteca biblioteca = new Biblioteca();
        try {
            biblioteca.carregar();
        } catch (IOException | BibliotecaException e) {
            System.out.println("Aviso: nao foi possivel carregar os dados (" + e.getMessage() + ").");
        }

        int opcao = -1;
        while (opcao != 0) {
            exibirMenu();
            opcao = lerInteiro("Opcao: ");

            // [CONCEITO] try/catch: excecoes de regra de negocio sao tratadas aqui
            try {
                switch (opcao) {
                    case 1: acaoCadastrarLivro(biblioteca); break;
                    case 2: acaoCadastrarUsuario(biblioteca); break;
                    case 3: acaoListarLivros(biblioteca); break;
                    case 4: acaoBuscarLivro(biblioteca); break;
                    case 5: acaoEmprestar(biblioteca); break;
                    case 6: acaoDevolver(biblioteca); break;
                    case 7: acaoListarUsuarios(biblioteca); break;
                    case 8: biblioteca.salvar(); break;
                    case 0:
                        biblioteca.salvar();
                        System.out.println("Encerrando o sistema. Ate logo!");
                        break;
                    default:
                        System.out.println("Opcao invalida.");
                }
            } catch (BibliotecaException e) {
                System.out.println(e.getMessage());
            } catch (IOException e) {
                System.out.println("Erro de arquivo: " + e.getMessage());
            }
        }
    }
}
