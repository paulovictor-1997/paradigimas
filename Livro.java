/**
 * Representa um livro do acervo.
 *
 * [CONCEITO] Classe, objeto, construtor e ENCAPSULAMENTO: os atributos sao
 * privados e so podem ser lidos/alterados por meio de metodos publicos.
 */
public class Livro {

    private int codigo;
    private String titulo;
    private String autor;
    private int ano;
    private boolean disponivel;

    // [CONCEITO] Construtor: inicializa o objeto no momento da criacao (new)
    public Livro(int codigo, String titulo, String autor, int ano) {
        this.codigo = codigo;
        this.titulo = titulo;
        this.autor = autor;
        this.ano = ano;
        this.disponivel = true;
    }

    // --- getters ---
    public int getCodigo()      { return codigo; }
    public String getTitulo()   { return titulo; }
    public String getAutor()    { return autor; }
    public int getAno()         { return ano; }
    public boolean isDisponivel() { return disponivel; }

    // --- setter com validacao ---
    public void setTitulo(String titulo) {
        if (titulo == null || titulo.trim().isEmpty()) {
            throw new IllegalArgumentException("O titulo nao pode ser vazio.");
        }
        this.titulo = titulo;
    }

    // --- comportamentos ---
    public void emprestar() throws BibliotecaException {
        if (!disponivel) {
            throw new BibliotecaException("Erro: o livro ja esta emprestado.");
        }
        disponivel = false;
    }

    public void devolver() {
        disponivel = true;
    }
}
