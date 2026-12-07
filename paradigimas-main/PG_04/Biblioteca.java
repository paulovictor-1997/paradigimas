import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.List;

public class Biblioteca {
    private static final Path ARQUIVO = Paths.get("livros.txt");
    private static final String SEPARADOR = "\t";

    private List<Livro> livros;

    public Biblioteca() {
        this.livros = new ArrayList<>();
        carregarLivros();
    }

    // Lê os livros gravados no arquivo (se ele existir)
    private void carregarLivros() {
        if (!Files.exists(ARQUIVO)) {
            return;
        }

        try {
            List<String> linhas = Files.readAllLines(ARQUIVO, StandardCharsets.UTF_8);
            for (String linha : linhas) {
                if (linha.trim().isEmpty()) {
                    continue;
                }
                String[] campos = linha.split(SEPARADOR, -1);
                if (campos.length < 5) {
                    continue; // linha inválida, ignora
                }
                try {
                    int id = Integer.parseInt(campos[0]);
                    int ano = Integer.parseInt(campos[3]);
                    String versao = campos[4].isEmpty() ? null : campos[4];
                    livros.add(new Livro(id, campos[1], campos[2], ano, versao));
                } catch (NumberFormatException e) {
                    // linha com número inválido, ignora
                }
            }
            if (!livros.isEmpty()) {
                System.out.println(livros.size() + " livro(s) carregado(s) do arquivo " + ARQUIVO + ".");
            }
        } catch (IOException e) {
            System.out.println("Erro ao ler o arquivo de livros: " + e.getMessage());
        }
    }

    // Grava todos os livros no arquivo de texto
    private void salvarLivros() {
        List<String> linhas = new ArrayList<>();
        for (Livro livro : livros) {
            linhas.add(livro.getId() + SEPARADOR
                    + limpar(livro.getTitulo()) + SEPARADOR
                    + limpar(livro.getAutor()) + SEPARADOR
                    + livro.getAnoPublicacao() + SEPARADOR
                    + (livro.getVersao() == null ? "" : livro.getVersao()));
        }

        try {
            Files.write(ARQUIVO, linhas, StandardCharsets.UTF_8);
        } catch (IOException e) {
            System.out.println("Erro ao salvar o arquivo de livros: " + e.getMessage());
        }
    }

    // Evita que tabulações e quebras de linha digitadas quebrem o formato do arquivo
    private String limpar(String texto) {
        return texto.replace("\t", " ").replace("\n", " ").replace("\r", " ");
    }

    // Verifica se já existe um livro com o mesmo ID
    public boolean idJaExiste(int id) {
        for (Livro livro : livros) {
            if (livro.getId() == id) {
                return true;
            }
        }
        return false;
    }

    // Verifica se já existe um livro com o mesmo título e autor (ignorando maiúsculas/minúsculas)
    public boolean tituloEAutorJaExistem(String titulo, String autor) {
        for (Livro livro : livros) {
            if (livro.getTitulo().equalsIgnoreCase(titulo) && livro.getAutor().equalsIgnoreCase(autor)) {
                return true;
            }
        }
        return false;
    }

    // Verifica se já existe um livro com o mesmo título, autor, ano E versão.
    // Livro sem versão informada é tratado como "1º" na comparação.
    public boolean livroIdenticoJaExiste(String titulo, String autor, int ano, String versao) {
        String versaoNova = (versao == null) ? "1\u00ba" : versao;
        for (Livro livro : livros) {
            String versaoExistente = (livro.getVersao() == null) ? "1\u00ba" : livro.getVersao();
            if (livro.getTitulo().equalsIgnoreCase(titulo)
                    && livro.getAutor().equalsIgnoreCase(autor)
                    && livro.getAnoPublicacao() == ano
                    && versaoExistente.equals(versaoNova)) {
                return true;
            }
        }
        return false;
    }

    public void cadastrarLivro(Livro livro) {
        livros.add(livro);
        salvarLivros();
        System.out.println("Livro cadastrado com sucesso!");
    }

    public void listarLivros() {
        if (livros.isEmpty()) {
            System.out.println("Nenhum livro cadastrado na biblioteca.");
            return;
        }

        System.out.println("\n--- Lista de Livros ---");
        for (Livro livro : livros) {
            System.out.println(livro);
        }
    }

    public void buscarLivroPorId(int id) {
        boolean encontrado = false;
        System.out.println("\n--- Resultado da Busca por ID ---");

        for (Livro livro : livros) {
            if (livro.getId() == id) {
                System.out.println(livro);
                encontrado = true;
                break;
            }
        }

        if (!encontrado) {
            System.out.println("Nenhum livro encontrado com o ID: " + id);
        }
    }

    public void buscarLivroPorTitulo(String termoBusca) {
        List<Livro> resultados = filtrarPorTitulo(termoBusca);
        System.out.println("\n--- Resultado da Busca por Título ---");

        if (resultados.isEmpty()) {
            System.out.println("Nenhum livro encontrado com o título: " + termoBusca);
            return;
        }
        for (Livro livro : resultados) {
            System.out.println(livro);
        }
    }

    // Retorna os livros cujo título contém o termo (ignorando maiúsculas/minúsculas)
    public List<Livro> filtrarPorTitulo(String termo) {
        List<Livro> resultados = new ArrayList<>();
        for (Livro livro : livros) {
            if (livro.getTitulo().toLowerCase().contains(termo.toLowerCase())) {
                resultados.add(livro);
            }
        }
        return resultados;
    }

    // Retorna os livros cujo autor contém o termo (ignorando maiúsculas/minúsculas)
    public List<Livro> filtrarPorAutor(String termo) {
        List<Livro> resultados = new ArrayList<>();
        for (Livro livro : livros) {
            if (livro.getAutor().toLowerCase().contains(termo.toLowerCase())) {
                resultados.add(livro);
            }
        }
        return resultados;
    }

    // Exclui um livro pelo ID
    public void excluirLivro(int id) {
        Iterator<Livro> iterator = livros.iterator();

        while (iterator.hasNext()) {
            Livro livro = iterator.next();
            if (livro.getId() == id) {
                iterator.remove();
                salvarLivros();
                System.out.println("Livro excluído com sucesso: " + livro);
                return;
            }
        }

        System.out.println("Nenhum livro encontrado com o ID: " + id);
    }
}
