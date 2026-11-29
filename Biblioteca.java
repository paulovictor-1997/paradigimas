import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.List;

/**
 * Controla todo o sistema: acervo, usuarios, emprestimos e persistencia.
 * [CONCEITO] Colecoes: ArrayList<T> (lista generica, tipada).
 */
public class Biblioteca {

    private static final String ARQ_LIVROS = "livros.txt";
    private static final String ARQ_USUARIOS = "usuarios.txt";

    // Listas privadas: so a propria classe as manipula (encapsulamento)
    private final List<Livro> livros = new ArrayList<>();
    private final List<Usuario> usuarios = new ArrayList<>();
    private final List<Emprestimo> emprestimos = new ArrayList<>();

    // ---------- consultas (devolvem copias para proteger o encapsulamento) ----------

    public List<Livro> getLivros()     { return new ArrayList<>(livros); }
    public List<Usuario> getUsuarios() { return new ArrayList<>(usuarios); }

    public Livro buscarLivro(int codigo) throws BibliotecaException {
        for (Livro l : livros) {
            if (l.getCodigo() == codigo) {
                return l;
            }
        }
        throw new BibliotecaException("Livro nao encontrado.");
    }

    public Usuario buscarUsuario(int codigo) throws BibliotecaException {
        for (Usuario u : usuarios) {
            if (u.getCodigo() == codigo) {
                return u;
            }
        }
        throw new BibliotecaException("Usuario nao encontrado.");
    }

    public List<Livro> buscarLivrosPorTitulo(String trecho) {
        List<Livro> encontrados = new ArrayList<>();
        for (Livro l : livros) {
            if (l.getTitulo().toLowerCase().contains(trecho.toLowerCase())) {
                encontrados.add(l);
            }
        }
        return encontrados;
    }

    /** Procura o emprestimo ativo de um livro; devolve null se nao houver. */
    private Emprestimo localizarEmprestimo(Livro livro) {
        for (Emprestimo e : emprestimos) {
            if (e.getLivro() == livro) {
                return e;
            }
        }
        return null;
    }

    /** Versao publica: lanca excecao se o livro nao existe ou nao esta emprestado. */
    public Emprestimo buscarEmprestimoAtivo(int codLivro) throws BibliotecaException {
        Emprestimo e = localizarEmprestimo(buscarLivro(codLivro));
        if (e == null) {
            throw new BibliotecaException("Erro: o livro nao esta emprestado.");
        }
        return e;
    }

    public String statusDoLivro(Livro livro) {
        Emprestimo e = localizarEmprestimo(livro);
        return (e == null) ? "Disponivel" : "Emprestado a " + e.getUsuario().getNome();
    }

    // ---------- cadastros ----------

    public void cadastrarLivro(Livro livro) throws BibliotecaException {
        for (Livro l : livros) {
            if (l.getCodigo() == livro.getCodigo()) {
                throw new BibliotecaException("Erro: ja existe um livro com esse codigo.");
            }
        }
        livros.add(livro);
    }

    public void cadastrarUsuario(Usuario usuario) throws BibliotecaException {
        for (Usuario u : usuarios) {
            if (u.getCodigo() == usuario.getCodigo()) {
                throw new BibliotecaException("Erro: ja existe um usuario com esse codigo.");
            }
        }
        usuarios.add(usuario);
    }

    // ---------- emprestimo e devolucao ----------

    public Emprestimo emprestarLivro(int codLivro, int codUsuario) throws BibliotecaException {
        Livro livro = buscarLivro(codLivro);
        Usuario usuario = buscarUsuario(codUsuario);
        livro.emprestar();                       // lanca excecao se ja emprestado
        Emprestimo e = new Emprestimo(livro, usuario);
        emprestimos.add(e);
        return e;
    }

    public Emprestimo devolverLivro(int codLivro) throws BibliotecaException {
        Emprestimo e = buscarEmprestimoAtivo(codLivro);
        e.getLivro().devolver();
        emprestimos.remove(e);
        return e;
    }

    // ---------- persistencia (mesmo formato dos programas em C e Python) ----------

    public void salvar() throws IOException {
        List<String> linhasLivros = new ArrayList<>();
        for (Livro l : livros) {
            Emprestimo e = localizarEmprestimo(l);
            int codUsuario = (e == null) ? 0 : e.getUsuario().getCodigo();
            linhasLivros.add(l.getCodigo() + "|" + l.getTitulo() + "|" + l.getAutor()
                    + "|" + l.getAno() + "|" + codUsuario);
        }
        Files.write(Paths.get(ARQ_LIVROS), linhasLivros, StandardCharsets.UTF_8);

        List<String> linhasUsuarios = new ArrayList<>();
        for (Usuario u : usuarios) {
            linhasUsuarios.add(u.getCodigo() + "|" + u.getNome() + "|" + u.getTipo());
        }
        Files.write(Paths.get(ARQ_USUARIOS), linhasUsuarios, StandardCharsets.UTF_8);

        System.out.println("Dados salvos em " + ARQ_LIVROS + " e " + ARQ_USUARIOS + ".");
    }

    public void carregar() throws IOException, BibliotecaException {
        // Usuarios primeiro: os emprestimos dependem deles
        if (Files.exists(Paths.get(ARQ_USUARIOS))) {
            for (String linha : Files.readAllLines(Paths.get(ARQ_USUARIOS), StandardCharsets.UTF_8)) {
                String[] c = linha.split("\\|", -1);
                if (c.length == 3) {
                    int codigo = Integer.parseInt(c[0]);
                    // POLIMORFISMO: a lista guarda Usuario; o objeto e Aluno ou Professor
                    Usuario u = (Integer.parseInt(c[2]) == 1)
                            ? new Aluno(codigo, c[1])
                            : new Professor(codigo, c[1]);
                    usuarios.add(u);
                }
            }
        }

        if (Files.exists(Paths.get(ARQ_LIVROS))) {
            for (String linha : Files.readAllLines(Paths.get(ARQ_LIVROS), StandardCharsets.UTF_8)) {
                String[] c = linha.split("\\|", -1);
                if (c.length == 5) {
                    Livro livro = new Livro(Integer.parseInt(c[0]), c[1], c[2], Integer.parseInt(c[3]));
                    livros.add(livro);
                    int codUsuario = Integer.parseInt(c[4]);
                    if (codUsuario != 0) {
                        Usuario usuario = buscarUsuario(codUsuario);
                        livro.emprestar();
                        emprestimos.add(new Emprestimo(livro, usuario));
                    }
                }
            }
        }

        if (!livros.isEmpty() || !usuarios.isEmpty()) {
            System.out.println("Dados carregados: " + livros.size() + " livro(s) e "
                    + usuarios.size() + " usuario(s).");
        }
    }
}
