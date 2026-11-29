/**
 * Associa um Livro a um Usuario.
 * [CONCEITO] Composicao/associacao: o objeto "tem um" Livro e "tem um" Usuario.
 */
public class Emprestimo {

    private final Livro livro;
    private final Usuario usuario;

    public Emprestimo(Livro livro, Usuario usuario) {
        this.livro = livro;
        this.usuario = usuario;
    }

    public Livro getLivro()       { return livro; }
    public Usuario getUsuario()   { return usuario; }

    public int calcularAtraso(int diasComLivro) {
        int prazo = usuario.prazoEmprestimo();          // POLIMORFISMO
        return Math.max(0, diasComLivro - prazo);
    }

    public double calcularMulta(int diasComLivro) {
        // POLIMORFISMO: a variavel e do tipo Usuario, mas o metodo executado
        // e o de Aluno ou o de Professor, conforme o objeto real.
        return usuario.calcularMulta(calcularAtraso(diasComLivro));
    }
}
