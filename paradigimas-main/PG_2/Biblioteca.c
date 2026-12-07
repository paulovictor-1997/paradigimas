/*
 * Sistema de Biblioteca em C
 * Compilar: gcc -Wall -o biblioteca biblioteca_curta.c
 * Os livros ficam em "livros.txt": id <TAB> titulo <TAB> autor <TAB> ano <TAB> versao
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

#define MAX_LIVROS 1000
#define TAM        100
#define TAM_LINHA  256
#define ARQUIVO    "livros.txt"

typedef struct {
    int  id;
    char titulo[TAM];
    char autor[TAM];
    int  ano;
    int  versao;            /* 0 = sem versão informada */
} Livro;

Livro livros[MAX_LIVROS];   /* "banco de dados" em memória */
int total = 0;

/* ---------- Texto ---------- */

void paraMinusculo(const char *origem, char *destino) {
    int i;
    for (i = 0; origem[i] != '\0' && i < TAM_LINHA - 1; i++)
        destino[i] = tolower((unsigned char) origem[i]);
    destino[i] = '\0';
}

int iguais(const char *a, const char *b) {          /* ignora maiúsculas */
    char x[TAM_LINHA], y[TAM_LINHA];
    paraMinusculo(a, x);
    paraMinusculo(b, y);
    return strcmp(x, y) == 0;
}

int contem(const char *texto, const char *termo) {  /* ignora maiúsculas */
    char x[TAM_LINHA], y[TAM_LINHA];
    paraMinusculo(texto, x);
    paraMinusculo(termo, y);
    return strstr(x, y) != NULL;
}

int soDigitos(const char *t) {
    int i;
    if (t[0] == '\0') return 0;
    for (i = 0; t[i] != '\0'; i++)
        if (!isdigit((unsigned char) t[i])) return 0;
    return 1;
}

void removerEspacos(char *t) {
    int ini = 0, fim = strlen(t) - 1;
    while (fim >= 0 && isspace((unsigned char) t[fim])) t[fim--] = '\0';
    while (isspace((unsigned char) t[ini])) ini++;
    memmove(t, t + ini, strlen(t + ini) + 1);
}

int estaEm(int vetor[], int n, int valor) {         /* o valor está no vetor? */
    int i;
    for (i = 0; i < n; i++)
        if (vetor[i] == valor) return 1;
    return 0;
}

/* ---------- Leitura do teclado ---------- */

void lerTexto(const char *msg, char *destino, int tamanho) {
    int c;
    while (1) {
        printf("%s", msg);
        if (fgets(destino, tamanho, stdin) == NULL) {
            printf("\nEntrada encerrada.\n");
            exit(0);
        }
        if (strchr(destino, '\n') == NULL)          /* linha maior que o vetor: descarta o resto */
            while ((c = getchar()) != '\n' && c != EOF) { }
        destino[strcspn(destino, "\n")] = '\0';
        removerEspacos(destino);

        if (destino[0] == '\0')
            printf("Campo obrigatório! Por favor, insira um valor válido.\n");
        else if ((int) strlen(destino) >= tamanho - 1)
            printf("Texto muito longo! Use no máximo %d caracteres.\n", tamanho - 2);
        else
            return;
    }
}

int lerInteiro(const char *msg) {                   /* só dígitos, até 9 */
    char entrada[TAM_LINHA];
    while (1) {
        lerTexto(msg, entrada, TAM_LINHA);
        if (soDigitos(entrada) && strlen(entrada) <= 9) return atoi(entrada);
        printf("Valor inválido! Por favor, digite apenas números inteiros.\n");
    }
}

int lerId(const char *msg) {                        /* mínimo 3 dígitos, sem zero à esquerda */
    char entrada[TAM_LINHA];
    while (1) {
        lerTexto(msg, entrada, TAM_LINHA);
        if (!soDigitos(entrada))      printf("ID inválido! Digite apenas números.\n");
        else if (strlen(entrada) < 3) printf("ID inválido! O ID deve ter no mínimo 3 dígitos (ex.: 123).\n");
        else if (entrada[0] == '0')   printf("ID inválido! O ID não pode começar com zero.\n");
        else if (strlen(entrada) > 9) printf("ID inválido! Número muito grande.\n");
        else return atoi(entrada);
    }
}

int lerVersao() {                                   /* aceita "2", "2º" ou "2°" */
    char entrada[TAM_LINHA];
    int n;
    while (1) {
        lerTexto("Digite a versão (ex.: 1, 2, 3): ", entrada, TAM_LINHA);
        n = 0;
        while (isdigit((unsigned char) entrada[n])) n++;   /* n = quantidade de dígitos */
        if (n == 0 || n > 9 || (entrada[n] != '\0' &&
            strcmp(entrada + n, "º") != 0 && strcmp(entrada + n, "°") != 0))
            printf("Opção inválida! Digite apenas o número da versão (ex.: 2).\n");
        else if (atoi(entrada) < 1)
            printf("Opção inválida! A versão deve ser 1 ou maior.\n");
        else
            return atoi(entrada);
    }
}

/* ---------- Arquivo ---------- */

void salvarLivros() {
    FILE *f = fopen(ARQUIVO, "w");
    int i;
    if (f == NULL) {
        printf("Erro ao salvar o arquivo de livros.\n");
        return;
    }
    for (i = 0; i < total; i++) {
        fprintf(f, "%d\t%s\t%s\t%d\t", livros[i].id, livros[i].titulo, livros[i].autor, livros[i].ano);
        if (livros[i].versao != 0) fprintf(f, "%d", livros[i].versao);
        fprintf(f, "\n");
    }
    fclose(f);
}

void carregarLivros() {
    FILE *f = fopen(ARQUIVO, "r");
    char linha[TAM_LINHA * 2];
    Livro l;
    if (f == NULL) return;                          /* arquivo ainda não existe */
    while (fgets(linha, sizeof(linha), f) != NULL && total < MAX_LIVROS) {
        l.versao = 0;
        /* %99[^\t] lê texto até a próxima tabulação; a versão é opcional */
        if (sscanf(linha, "%d\t%99[^\t]\t%99[^\t]\t%d\t%d",
                   &l.id, l.titulo, l.autor, &l.ano, &l.versao) >= 4)
            livros[total++] = l;
    }
    fclose(f);
    if (total > 0) printf("%d livro(s) carregado(s) do arquivo %s.\n", total, ARQUIVO);
}

/* ---------- Operações ---------- */

void mostrarLivro(Livro l) {
    printf("ID: %d | Título: %s | Autor: %s | Ano: %d", l.id, l.titulo, l.autor, l.ano);
    if (l.versao != 0) printf(" | Versão: %dº", l.versao);
    printf("\n");
}

int posicaoPorId(int id) {                          /* -1 se não achar */
    int i;
    for (i = 0; i < total; i++)
        if (livros[i].id == id) return i;
    return -1;
}

int tituloEAutorJaExistem(const char *titulo, const char *autor) {
    int i;
    for (i = 0; i < total; i++)
        if (iguais(livros[i].titulo, titulo) && iguais(livros[i].autor, autor)) return 1;
    return 0;
}

/* Mesmo título, autor, ano e versão? Versão 0 conta como versão 1. */
int livroIdenticoJaExiste(Livro n) {
    int i, vNova = (n.versao == 0) ? 1 : n.versao, vAntiga;
    for (i = 0; i < total; i++) {
        vAntiga = (livros[i].versao == 0) ? 1 : livros[i].versao;
        if (iguais(livros[i].titulo, n.titulo) && iguais(livros[i].autor, n.autor) &&
            livros[i].ano == n.ano && vAntiga == vNova) return 1;
    }
    return 0;
}

/* Guarda em ids[] os IDs dos livros cujo título (porAutor = 0) ou autor (porAutor = 1)
   contém o termo. Retorna quantos foram encontrados. */
int filtrar(int porAutor, const char *termo, int ids[]) {
    int i, qtd = 0;
    for (i = 0; i < total; i++)
        if (contem(porAutor ? livros[i].autor : livros[i].titulo, termo))
            ids[qtd++] = livros[i].id;
    return qtd;
}

void excluirLivro(int id) {
    int i, pos = posicaoPorId(id);
    if (pos == -1) {
        printf("Nenhum livro encontrado com o ID: %d\n", id);
        return;
    }
    printf("Livro excluído com sucesso: ");
    mostrarLivro(livros[pos]);
    for (i = pos; i < total - 1; i++)               /* "puxa" os próximos uma posição para trás */
        livros[i] = livros[i + 1];
    total--;
    salvarLivros();
}

/* ---------- Telas do menu ---------- */

void cadastrarLivro() {                             /* duplicidade: recomeça desde o ID */
    Livro novo;
    while (1) {
        novo.id = lerId("Digite o ID do livro (mínimo 3 dígitos, ex.: 123): ");
        if (posicaoPorId(novo.id) != -1) {
            printf("Opção inválida! Já existe um livro com o ID %d. Digite outro valor.\n\n", novo.id);
            continue;
        }
        lerTexto("Digite o título do livro: ", novo.titulo, TAM);
        lerTexto("Digite o autor do livro: ", novo.autor, TAM);
        novo.ano = lerInteiro("Digite o ano de publicação: ");
        novo.versao = 0;
        if (tituloEAutorJaExistem(novo.titulo, novo.autor)) {
            printf("\nJá existe um livro com esse título e autor. Informe a versão do livro.\n");
            novo.versao = lerVersao();
        }
        if (livroIdenticoJaExiste(novo)) {
            printf("Opção inválida! Já existe um livro com esse mesmo título, autor, ano e versão. "
                   "Refaça o cadastro desde o ID.\n\n");
            continue;
        }
        if (total >= MAX_LIVROS) {
            printf("A biblioteca está cheia!\n");
            return;
        }
        livros[total++] = novo;
        salvarLivros();
        printf("Livro cadastrado com sucesso!\n");
        return;
    }
}

void buscarLivros() {
    int i, pos, tipo, qtd, ids[MAX_LIVROS];
    char termo[TAM];
    printf("\nComo deseja buscar?\n1 - Buscar por ID\n2 - Buscar por Título\n");
    tipo = lerInteiro("Escolha: ");
    if (tipo == 1) {
        pos = posicaoPorId(lerInteiro("Digite o ID do livro: "));
        printf("\n--- Resultado da Busca por ID ---\n");
        if (pos == -1) printf("Nenhum livro encontrado com esse ID.\n");
        else mostrarLivro(livros[pos]);
    } else if (tipo == 2) {
        lerTexto("Digite o título (ou parte dele): ", termo, TAM);
        qtd = filtrar(0, termo, ids);
        printf("\n--- Resultado da Busca por Título ---\n");
        if (qtd == 0) printf("Nenhum livro encontrado com o título: %s\n", termo);
        for (i = 0; i < qtd; i++) mostrarLivro(livros[posicaoPorId(ids[i])]);
    } else {
        printf("Opção de busca inválida.\n");
    }
}

/* Lê IDs separados por vírgula, TODOS ou C. Guarda em escolhidos[] e retorna a
   quantidade (0 = cancelou). Só aceita IDs que estão em encontrados[]. */
int lerIdsParaExcluir(int encontrados[], int qtdEnc, int escolhidos[]) {
    char entrada[TAM_LINHA], *parte;
    int i, id, qtd, valido;
    while (1) {
        lerTexto("Digite o(s) ID(s) a excluir separados por vírgula, "
                 "TODOS para excluir todos ou C para cancelar: ", entrada, TAM_LINHA);
        if (iguais(entrada, "C")) return 0;
        if (iguais(entrada, "TODOS")) {
            for (i = 0; i < qtdEnc; i++) escolhidos[i] = encontrados[i];
            return qtdEnc;
        }
        qtd = 0;
        valido = 1;
        for (parte = strtok(entrada, ","); parte != NULL && valido; parte = strtok(NULL, ",")) {
            removerEspacos(parte);
            if (!soDigitos(parte) || strlen(parte) > 9) {
                printf("Entrada inválida: \"%s\". Use apenas números separados por vírgula.\n", parte);
                valido = 0;
            } else if (!estaEm(encontrados, qtdEnc, atoi(parte))) {
                printf("O ID %s não está entre os livros encontrados.\n", parte);
                valido = 0;
            } else {
                id = atoi(parte);
                if (!estaEm(escolhidos, qtd, id)) escolhidos[qtd++] = id;
            }
        }
        if (valido) return qtd;
    }
}

void excluirLivros() {
    int i, tipo, qtdEnc, qtdEsc, encontrados[MAX_LIVROS], escolhidos[MAX_LIVROS];
    char termo[TAM], resposta[TAM_LINHA];
    printf("\nComo deseja excluir?\n1 - Excluir por ID\n2 - Excluir por Título\n3 - Excluir por Autor\n");
    tipo = lerInteiro("Escolha: ");
    if (tipo == 1) {
        excluirLivro(lerInteiro("Digite o ID do livro a ser excluído: "));
        return;
    }
    if (tipo != 2 && tipo != 3) {
        printf("Opção de exclusão inválida.\n");
        return;
    }
    lerTexto(tipo == 2 ? "Digite o título (ou parte dele): " : "Digite o autor (ou parte dele): ", termo, TAM);
    qtdEnc = filtrar(tipo == 3, termo, encontrados);
    if (qtdEnc == 0) {
        printf("Nenhum livro encontrado.\n");
        return;
    }
    printf("\n--- Livros encontrados ---\n");
    for (i = 0; i < qtdEnc; i++) mostrarLivro(livros[posicaoPorId(encontrados[i])]);

    if (qtdEnc == 1) {                              /* um resultado: pede confirmação */
        lerTexto("Deseja excluir este livro? (S/N): ", resposta, TAM_LINHA);
        if (iguais(resposta, "S")) excluirLivro(encontrados[0]);
        else printf("Exclusão cancelada.\n");
        return;
    }
    qtdEsc = lerIdsParaExcluir(encontrados, qtdEnc, escolhidos);   /* vários: usuário escolhe */
    if (qtdEsc == 0) printf("Exclusão cancelada.\n");
    for (i = 0; i < qtdEsc; i++) excluirLivro(escolhidos[i]);
}

/* ---------- Programa principal ---------- */

int main() {
    int i, opcao = 0;
    carregarLivros();
    while (opcao != 5) {
        printf("\n=== MENU BIBLIOTECA ===\n1 - Cadastrar livro\n2 - Listar livros\n");
        printf("3 - Buscar livros\n4 - Excluir livro\n5 - Sair\n");
        opcao = lerInteiro("Escolha uma opção: ");
        switch (opcao) {
            case 1: cadastrarLivro(); break;
            case 2:
                if (total == 0) printf("Nenhum livro cadastrado na biblioteca.\n");
                else printf("\n--- Lista de Livros ---\n");
                for (i = 0; i < total; i++) mostrarLivro(livros[i]);
                break;
            case 3: buscarLivros(); break;
            case 4: excluirLivros(); break;
            case 5: printf("Encerrando o programa. Até logo!\n"); break;
            default: printf("Opção inválida! Tente novamente.\n");
        }
    }
    return 0;
}