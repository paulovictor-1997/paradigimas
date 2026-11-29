/**
 * [CONCEITO] Excecao personalizada (checked): herda de Exception.
 * Representa qualquer violacao de regra de negocio da biblioteca.
 * Por ser "checked", o compilador obriga quem a pode lancar a declarar
 * "throws" e quem a chama a tratar com try/catch.
 */
public class BibliotecaException extends Exception {

    public BibliotecaException(String mensagem) {
        super(mensagem);    // repassa a mensagem para a superclasse
    }
}
