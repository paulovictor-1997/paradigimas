/**
 * [CONCEITO] ABSTRACAO: classe abstrata. Nao pode ser instanciada com "new";
 * define o contrato (metodos abstratos) que Aluno e Professor devem cumprir.
 */
public abstract class Usuario {

    private int codigo;
    private String nome;

    public Usuario(int codigo, String nome) {
        this.codigo = codigo;
        this.nome = nome;
    }

    public int getCodigo()    { return codigo; }
    public String getNome()   { return nome; }

    // [CONCEITO] Metodos abstratos: sem corpo; cada subclasse os implementa
    public abstract int getTipo();                       // 1 = Aluno, 2 = Professor
    public abstract String getNomeTipo();
    public abstract int prazoEmprestimo();               // dias
    public abstract double calcularMulta(int diasAtraso);
}
