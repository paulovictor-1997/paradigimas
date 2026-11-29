import java.util.ArrayList;
import java.util.List;


public class Biblioteca {
    private List<Livro> livros;

    public Biblioteca() {
        this.livros = new ArrayList<>();
    }

    
    public boolean livroJaExiste(Livro novoLivro) {
        for (Livro livro : livros) {
            boolean mesmoId = livro.getId() == novoLivro.getId();
            boolean mesmoTitulo = livro.getTitulo().equalsIgnoreCase(novoLivro.getTitulo());
            boolean mesmoAutor = livro.getAutor().equalsIgnoreCase(novoLivro.getAutor());
            boolean mesmoAno = livro.getAnoPublicacao() == novoLivro.getAnoPublicacao();

            if (mesmoId && mesmoTitulo && mesmoAutor && mesmoAno) {
                return true;
            }
        }
        return false;
    }

    
    public void cadastrarLivro(Livro livro) {
        livros.add(livro);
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
        boolean encontrado = false;
        System.out.println("\n--- Resultado da Busca por Título ---");

        for (Livro livro : livros) {
            if (livro.getTitulo().toLowerCase().contains(termoBusca.toLowerCase())) {
                System.out.println(livro);
                encontrado = true;
            }
        }

        if (!encontrado) {
            System.out.println("Nenhum livro encontrado com o título: " + termoBusca);
        }
    }
}






/*public class Biblioteca {
    private List<Livro> livros;

    public Biblioteca() {
        this.livros = new ArrayList<>();
    }

    // 1 - Cadastrar livro
    public void cadastrarLivro(Livro livro) {
        livros.add(livro);
        System.out.println("Livro cadastrado com sucesso!");
    }

    // 2 - Listar todos os livros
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

    // 3A - Buscar livro por ID
    public void buscarLivroPorId(int id) {
        boolean encontrado = false;
        System.out.println("\n--- Resultado da Busca por ID ---");

        for (Livro livro : livros) {
            if (livro.getId() == id) {
                System.out.println(livro);
                encontrado = true;
                break; // Como o ID é único, já pode parar de procurar
            }
        }

        if (!encontrado) {
            System.out.println("Nenhum livro encontrado com o ID: " + id);
        }
    }

    // 3B - Buscar livro por Título
    public void buscarLivroPorTitulo(String termoBusca) {
        boolean encontrado = false;
        System.out.println("\n--- Resultado da Busca por Título ---");

        for (Livro livro : livros) {
            if (livro.getTitulo().toLowerCase().contains(termoBusca.toLowerCase())) {
                System.out.println(livro);
                encontrado = true;
            }
        }

        if (!encontrado) {
            System.out.println("Nenhum livro encontrado com o título: " + termoBusca);
        }
    }
}*/