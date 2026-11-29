/**
 * Professor "e um" Usuario, com prazo maior e multa menor que o Aluno.
 */
public class Professor extends Usuario {

    private static final double MULTA_POR_DIA = 0.50;
    private static final int PRAZO = 15;

    public Professor(int codigo, String nome) {
        super(codigo, nome);
    }

    @Override
    public int getTipo() { return 2; }

    @Override
    public String getNomeTipo() { return "Professor"; }

    @Override
    public int prazoEmprestimo() { return PRAZO; }

    @Override
    public double calcularMulta(int diasAtraso) {
        return diasAtraso * MULTA_POR_DIA;
    }
}
