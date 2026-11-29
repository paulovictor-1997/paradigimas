/*
 * ============================================================================
 *  SISTEMA DE GERENCIAMENTO DE BIBLIOTECA
 *  Paradigma: ESTRUTURADO  |  Linguagem: C
 * ----------------------------------------------------------------------------
 *  Conceitos demonstrados (procure pelas marcas [CONCEITO] nos comentarios):
 *    - Tipos primitivos (int, float, char)
 *    - Registros (struct) e definicao de tipos (typedef)
 *    - Vetores (arrays) de registros e strings (vetores de char)
 *    - Constantes simbolicas (#define)
 *    - Estruturas de selecao (if/else, switch)
 *    - Estruturas de repeticao (for, while, do-while)
 *    - Funcoes: parametros, retorno de valor e procedimentos (void)
 *    - Passagem de parametros por valor e por referencia (ponteiros)
 *    - Entrada e saida (printf, fgets, sscanf)
 *    - Manipulacao de arquivos texto (fopen, fprintf, fscanf, fclose)
 *
 *  Compilacao:  gcc biblioteca.c -o biblioteca -Wall
 *  Execucao:    ./biblioteca        (Windows: biblioteca.exe)
 * ============================================================================
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

/* [CONCEITO] Constantes simbolicas: facilitam a manutencao do programa */
#define MAX_LIVROS    100
#define MAX_USUARIOS  100
#define TAM_TEXTO     100
#define TAM_LINHA     256
#define ARQ_LIVROS    "livros.txt"
#define ARQ_USUARIOS  "usuarios.txt"

#define ALUNO      1
#define PROFESSOR  2

/* [CONCEITO] Registro (struct): agrupa dados de tipos diferentes em um so tipo */
typedef struct {
    int  codigo;
    char titulo[TAM_TEXTO];   /* [CONCEITO] String = vetor de char */
    char autor[TAM_TEXTO];
    int  ano;
    int  codUsuario;          /* codigo de quem esta com o livro; 0 = disponivel */
} Livro;

typedef struct {
    int  codigo;
    char nome[TAM_TEXTO];
    int  tipo;                /* ALUNO ou PROFESSOR */
} Usuario;

/* ============================================================================
 *  FUNCOES AUXILIARES DE ENTRADA
 * ========================================================================== */

/* Le uma linha de texto (com espacos) e remove o '\n' final.
 * O caractere '|' e trocado por '-' porque ele e o separador do arquivo.
 * [CONCEITO] Passagem por referencia: 'destino' e um ponteiro para o vetor. */
void lerTexto(const char *mensagem, char *destino, int tamanho) {
    printf("%s", mensagem);
    if (fgets(destino, tamanho, stdin) == NULL) {
        destino[0] = '\0';
        return;
    }
    destino[strcspn(destino, "\r\n")] = '\0';
    for (int i = 0; destino[i] != '\0'; i++) {
        if (destino[i] == '|') {
            destino[i] = '-';
        }
    }
}

/* Le um numero inteiro, repetindo ate o usuario digitar um valor valido.
 * [CONCEITO] Funcao com retorno de valor (int) e laco while. */
int lerInteiro(const char *mensagem) {
    char linha[TAM_LINHA];
    int valor;

    while (1) {
        printf("%s", mensagem);
        if (fgets(linha, sizeof(linha), stdin) == NULL) {
            printf("\nEntrada encerrada.\n");
            exit(0);
        }
        if (sscanf(linha, "%d", &valor) == 1) {
            return valor;
        }
        printf("Valor invalido. Digite um numero inteiro.\n");
    }
}

/* Verifica se 'trecho' aparece dentro de 'texto', ignorando maiusculas.
 * Retorna 1 (verdadeiro) ou 0 (falso). */
int contemTexto(const char *texto, const char *trecho) {
    int n = (int) strlen(texto);
    int m = (int) strlen(trecho);

    for (int i = 0; i + m <= n; i++) {
        int j = 0;
        while (j < m && tolower((unsigned char) texto[i + j]) ==
                        tolower((unsigned char) trecho[j])) {
            j++;
        }
        if (j == m) {
            return 1;
        }
    }
    return 0;
}

/* ============================================================================
 *  REGRAS DE NEGOCIO (dependem do tipo de usuario)
 * ========================================================================== */

/* [CONCEITO] Estrutura de selecao multipla (switch) */
int prazoEmprestimo(int tipo) {
    switch (tipo) {
        case ALUNO:     return 7;
        case PROFESSOR: return 15;
        default:        return 0;
    }
}

float multaPorDia(int tipo) {
    switch (tipo) {
        case ALUNO:     return 1.00f;
        case PROFESSOR: return 0.50f;
        default:        return 0.0f;
    }
}

const char *nomeTipo(int tipo) {
    return (tipo == ALUNO) ? "Aluno" : "Professor";
}

/* ============================================================================
 *  FUNCOES DE BUSCA
 *  Retornam a posicao no vetor ou -1 se nao encontrarem.
 * ========================================================================== */

int buscarIndiceLivro(const Livro livros[], int qtd, int codigo) {
    for (int i = 0; i < qtd; i++) {            /* [CONCEITO] laco for */
        if (livros[i].codigo == codigo) {
            return i;
        }
    }
    return -1;
}

int buscarIndiceUsuario(const Usuario usuarios[], int qtd, int codigo) {
    for (int i = 0; i < qtd; i++) {
        if (usuarios[i].codigo == codigo) {
            return i;
        }
    }
    return -1;
}

/* ============================================================================
 *  EXIBICAO
 * ========================================================================== */

void exibirCabecalhoLivros(void) {
    printf("%-6s %-30s %-20s %-6s %s\n", "Cod", "Titulo", "Autor", "Ano", "Status");
    printf("------------------------------------------------------------------------------\n");
}

void exibirLivro(const Livro *l, const Usuario usuarios[], int qtdU) {
    char status[TAM_TEXTO + 30];

    if (l->codUsuario == 0) {
        strcpy(status, "Disponivel");
    } else {
        int i = buscarIndiceUsuario(usuarios, qtdU, l->codUsuario);
        if (i >= 0) {
            snprintf(status, sizeof(status), "Emprestado a %s", usuarios[i].nome);
        } else {
            snprintf(status, sizeof(status), "Emprestado (usuario %d)", l->codUsuario);
        }
    }
    printf("%-6d %-30.30s %-20.20s %-6d %s\n",
           l->codigo, l->titulo, l->autor, l->ano, status);
}

void listarLivros(const Livro livros[], int qtdL, const Usuario usuarios[], int qtdU) {
    if (qtdL == 0) {
        printf("Nenhum livro cadastrado.\n");
        return;
    }
    exibirCabecalhoLivros();
    for (int i = 0; i < qtdL; i++) {
        exibirLivro(&livros[i], usuarios, qtdU);
    }
}

void listarUsuarios(const Usuario usuarios[], int qtd) {
    if (qtd == 0) {
        printf("Nenhum usuario cadastrado.\n");
        return;
    }
    printf("%-6s %-30s %-12s %-8s %s\n", "Cod", "Nome", "Tipo", "Prazo", "Multa/dia");
    printf("------------------------------------------------------------------------------\n");
    for (int i = 0; i < qtd; i++) {
        printf("%-6d %-30.30s %-12s %-8d R$ %.2f\n",
               usuarios[i].codigo, usuarios[i].nome, nomeTipo(usuarios[i].tipo),
               prazoEmprestimo(usuarios[i].tipo), multaPorDia(usuarios[i].tipo));
    }
}

/* ============================================================================
 *  OPERACOES DO SISTEMA
 * ========================================================================== */

/* [CONCEITO] Passagem por referencia: 'qtd' e um ponteiro (int *), assim a
 * funcao consegue alterar a variavel 'qtdLivros' que pertence a main(). */
void cadastrarLivro(Livro livros[], int *qtd) {
    Livro novo;

    if (*qtd >= MAX_LIVROS) {
        printf("Erro: limite de livros atingido.\n");
        return;
    }

    novo.codigo = lerInteiro("Codigo: ");
    lerTexto("Titulo: ", novo.titulo, TAM_TEXTO);
    lerTexto("Autor: ", novo.autor, TAM_TEXTO);
    novo.ano = lerInteiro("Ano: ");
    novo.codUsuario = 0;

    if (buscarIndiceLivro(livros, *qtd, novo.codigo) >= 0) {
        printf("Erro: ja existe um livro com esse codigo.\n");
        return;
    }

    livros[*qtd] = novo;      /* copia o registro para o vetor */
    (*qtd)++;                 /* altera a variavel original de main() */
    printf("Livro cadastrado com sucesso!\n");
}

void cadastrarUsuario(Usuario usuarios[], int *qtd) {
    Usuario novo;

    if (*qtd >= MAX_USUARIOS) {
        printf("Erro: limite de usuarios atingido.\n");
        return;
    }

    novo.codigo = lerInteiro("Codigo: ");
    lerTexto("Nome: ", novo.nome, TAM_TEXTO);
    novo.tipo = lerInteiro("Tipo (1-Aluno, 2-Professor): ");

    if (novo.tipo != ALUNO && novo.tipo != PROFESSOR) {
        printf("Erro: tipo de usuario invalido.\n");
        return;
    }
    if (buscarIndiceUsuario(usuarios, *qtd, novo.codigo) >= 0) {
        printf("Erro: ja existe um usuario com esse codigo.\n");
        return;
    }

    usuarios[*qtd] = novo;
    (*qtd)++;
    printf("Usuario cadastrado com sucesso!\n");
}

void buscarLivro(const Livro livros[], int qtdL, const Usuario usuarios[], int qtdU) {
    int opcao = lerInteiro("Buscar por (1-Codigo, 2-Titulo): ");

    if (opcao == 1) {
        int codigo = lerInteiro("Codigo: ");
        int i = buscarIndiceLivro(livros, qtdL, codigo);
        if (i < 0) {
            printf("Livro nao encontrado.\n");
        } else {
            exibirCabecalhoLivros();
            exibirLivro(&livros[i], usuarios, qtdU);
        }
    } else if (opcao == 2) {
        char trecho[TAM_TEXTO];
        int encontrados = 0;

        lerTexto("Titulo (ou parte dele): ", trecho, TAM_TEXTO);
        for (int i = 0; i < qtdL; i++) {
            if (contemTexto(livros[i].titulo, trecho)) {
                if (encontrados == 0) {
                    exibirCabecalhoLivros();
                }
                exibirLivro(&livros[i], usuarios, qtdU);
                encontrados++;
            }
        }
        if (encontrados == 0) {
            printf("Livro nao encontrado.\n");
        }
    } else {
        printf("Opcao invalida.\n");
    }
}

void emprestarLivro(Livro livros[], int qtdL, const Usuario usuarios[], int qtdU) {
    int codLivro = lerInteiro("Codigo do livro: ");
    int codUsuario = lerInteiro("Codigo do usuario: ");

    int iL = buscarIndiceLivro(livros, qtdL, codLivro);
    if (iL < 0) {
        printf("Livro nao encontrado.\n");
        return;
    }
    int iU = buscarIndiceUsuario(usuarios, qtdU, codUsuario);
    if (iU < 0) {
        printf("Usuario nao encontrado.\n");
        return;
    }
    if (livros[iL].codUsuario != 0) {
        printf("Erro: o livro ja esta emprestado.\n");
        return;
    }

    livros[iL].codUsuario = codUsuario;
    printf("Emprestimo realizado! '%s' emprestado a %s (%s). Prazo: %d dias.\n",
           livros[iL].titulo, usuarios[iU].nome, nomeTipo(usuarios[iU].tipo),
           prazoEmprestimo(usuarios[iU].tipo));
}

void devolverLivro(Livro livros[], int qtdL, const Usuario usuarios[], int qtdU) {
    int codLivro = lerInteiro("Codigo do livro: ");

    int iL = buscarIndiceLivro(livros, qtdL, codLivro);
    if (iL < 0) {
        printf("Livro nao encontrado.\n");
        return;
    }
    if (livros[iL].codUsuario == 0) {
        printf("Erro: o livro nao esta emprestado.\n");
        return;
    }

    int dias = lerInteiro("Quantos dias o livro ficou emprestado? ");
    if (dias < 0) {
        printf("Erro: numero de dias invalido.\n");
        return;
    }

    int iU = buscarIndiceUsuario(usuarios, qtdU, livros[iL].codUsuario);
    if (iU < 0) {
        printf("Usuario do emprestimo nao encontrado.\n");
        return;
    }

    int prazo = prazoEmprestimo(usuarios[iU].tipo);
    int atraso = (dias > prazo) ? (dias - prazo) : 0;
    float multa = atraso * multaPorDia(usuarios[iU].tipo);   /* int * float -> float */

    livros[iL].codUsuario = 0;    /* livro volta a ficar disponivel */

    printf("Livro '%s' devolvido por %s.\n", livros[iL].titulo, usuarios[iU].nome);
    if (atraso > 0) {
        printf("Atraso de %d dia(s). Multa: R$ %.2f\n", atraso, multa);
    } else {
        printf("Devolucao no prazo. Sem multa.\n");
    }
}

/* ============================================================================
 *  PERSISTENCIA EM ARQUIVO TEXTO (campos separados por '|')
 * ========================================================================== */

void salvarDados(const Livro livros[], int qtdL, const Usuario usuarios[], int qtdU) {
    FILE *f = fopen(ARQ_LIVROS, "w");
    if (f == NULL) {
        printf("Erro ao gravar %s.\n", ARQ_LIVROS);
        return;
    }
    for (int i = 0; i < qtdL; i++) {
        fprintf(f, "%d|%s|%s|%d|%d\n", livros[i].codigo, livros[i].titulo,
                livros[i].autor, livros[i].ano, livros[i].codUsuario);
    }
    fclose(f);

    f = fopen(ARQ_USUARIOS, "w");
    if (f == NULL) {
        printf("Erro ao gravar %s.\n", ARQ_USUARIOS);
        return;
    }
    for (int i = 0; i < qtdU; i++) {
        fprintf(f, "%d|%s|%d\n", usuarios[i].codigo, usuarios[i].nome, usuarios[i].tipo);
    }
    fclose(f);

    printf("Dados salvos em %s e %s.\n", ARQ_LIVROS, ARQ_USUARIOS);
}

void carregarDados(Livro livros[], int *qtdL, Usuario usuarios[], int *qtdU) {
    FILE *f = fopen(ARQ_LIVROS, "r");
    if (f != NULL) {
        while (*qtdL < MAX_LIVROS &&
               fscanf(f, "%d|%99[^|]|%99[^|]|%d|%d\n",
                      &livros[*qtdL].codigo, livros[*qtdL].titulo,
                      livros[*qtdL].autor, &livros[*qtdL].ano,
                      &livros[*qtdL].codUsuario) == 5) {
            (*qtdL)++;
        }
        fclose(f);
    }

    f = fopen(ARQ_USUARIOS, "r");
    if (f != NULL) {
        while (*qtdU < MAX_USUARIOS &&
               fscanf(f, "%d|%99[^|]|%d\n",
                      &usuarios[*qtdU].codigo, usuarios[*qtdU].nome,
                      &usuarios[*qtdU].tipo) == 3) {
            (*qtdU)++;
        }
        fclose(f);
    }

    if (*qtdL > 0 || *qtdU > 0) {
        printf("Dados carregados: %d livro(s) e %d usuario(s).\n", *qtdL, *qtdU);
    }
}

/* ============================================================================
 *  MENU E PROGRAMA PRINCIPAL
 * ========================================================================== */

void exibirMenu(void) {
    printf("\n===== SISTEMA DE BIBLIOTECA =====\n");
    printf("1 - Cadastrar livro\n");
    printf("2 - Cadastrar usuario\n");
    printf("3 - Listar livros\n");
    printf("4 - Buscar livro\n");
    printf("5 - Emprestar livro\n");
    printf("6 - Devolver livro\n");
    printf("7 - Listar usuarios\n");
    printf("8 - Salvar dados\n");
    printf("0 - Sair\n");
}

int main(void) {
    /* Os vetores e contadores ficam em main() e sao passados as funcoes. */
    Livro   livros[MAX_LIVROS];
    Usuario usuarios[MAX_USUARIOS];
    int qtdLivros = 0;
    int qtdUsuarios = 0;
    int opcao;

    carregarDados(livros, &qtdLivros, usuarios, &qtdUsuarios);   /* & = endereco */

    do {                                                          /* [CONCEITO] do-while */
        exibirMenu();
        opcao = lerInteiro("Opcao: ");

        switch (opcao) {
            case 1: cadastrarLivro(livros, &qtdLivros); break;
            case 2: cadastrarUsuario(usuarios, &qtdUsuarios); break;
            case 3: listarLivros(livros, qtdLivros, usuarios, qtdUsuarios); break;
            case 4: buscarLivro(livros, qtdLivros, usuarios, qtdUsuarios); break;
            case 5: emprestarLivro(livros, qtdLivros, usuarios, qtdUsuarios); break;
            case 6: devolverLivro(livros, qtdLivros, usuarios, qtdUsuarios); break;
            case 7: listarUsuarios(usuarios, qtdUsuarios); break;
            case 8: salvarDados(livros, qtdLivros, usuarios, qtdUsuarios); break;
            case 0:
                salvarDados(livros, qtdLivros, usuarios, qtdUsuarios);
                printf("Encerrando o sistema. Ate logo!\n");
                break;
            default:
                printf("Opcao invalida.\n");
        }
    } while (opcao != 0);

    return 0;
}
