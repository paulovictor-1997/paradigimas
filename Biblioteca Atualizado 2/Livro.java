public class Livro {
    private int id;
    private String titulo;
    private String autor;
    private int anoPublicacao;
    private String versao; 

    public Livro(int id, String titulo, String autor, int anoPublicacao) {
        this(id, titulo, autor, anoPublicacao, null);
    }

    public Livro(int id, String titulo, String autor, int anoPublicacao, String versao) {
        this.id = id;
        this.titulo = titulo;
        this.autor = autor;
        this.anoPublicacao = anoPublicacao;
        this.versao = versao;
    }

    public int getId() {
        return id;
    }

    public String getTitulo() {
        return titulo;
    }

    public String getAutor() {
        return autor;
    }

    public int getAnoPublicacao() {
        return anoPublicacao;
    }

    public String getVersao() {
        return versao;
    }

    @Override
    public String toString() {
        String texto = "ID: " + id + " | Título: " + titulo + " | Autor: " + autor + " | Ano: " + anoPublicacao;
        if (versao != null) {
            texto += " | Versão: " + versao;
        }
        return texto;
    }
}
