

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

#define MAX_LIVROS 100
#define TAM_TEXTO 100
#define TAM_LINHA 256
#define ARQ_LIVROS "livros.txt"

typedef struct {
    int  codigo;
    char titulo[TAM_TEXTO];
    char autor[TAM_TEXTO];
    int  ano;
    int  codUsuario;
} Livro;

void ExibirOpcoes(void) {

    printf("1-Cadastro de livros\n");
    printf("2-Listar livros\n");
    printf("3-Buscar livros\n");
    printf("4-Salvar registro\n");
    printf("5-Sair\n"); 

    return 0;
}

int main (void) {
    Livro livros[MAX_LIVROS];
    int qtdLivros = 0;
    int opcao;








    do {
        ExibirOpcoes()
    }
}


