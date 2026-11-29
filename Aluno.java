/**
 * [CONCEITO] HERANCA: Aluno "e um" Usuario (extends).
 * [CONCEITO] POLIMORFISMO / SOBRESCRITA: cada metodo abaixo implementa
 * (@Override) o comportamento abstrato definido em Usuario.
 */
public class Aluno extends Usuario {

    private static final double MULTA_POR_DIA = 1.00;
    private static final int PRAZO = 7;

    public Aluno(int codigo, String nome) {
        super(codigo, nome);    // chama o construtor da superclasse
    }

    @Override
    public int getTipo() { return 1; }

    @Override
    public String getNomeTipo() { return "Aluno"; }

    @Override
    public int prazoEmprestimo() { return PRAZO; }

    @Override
    public double calcularMulta(int diasAtraso) {
        return diasAtraso * MULTA_POR_DIA;
    }
}
