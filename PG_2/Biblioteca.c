#include <stdio.h>
#include <string.h>

// Define um limite máximo para o sistema
#define max_livros 50

// Estrutura de dados
struct Livro {
    int id;
    char titulo[50];
    char autor[50];
    int emprestado; // 0 = Disponível, 1 = Emprestado
};

// Variáveis globais
struct Livro biblioteca[max_livros];
int total_livros = 0;

// Funções do sistema
void cadastrar_livro() {
    if (total_livros >= max_livros) {
        printf("\nErro: A biblioteca esta cheia!\n");
        return;
    }

    struct Livro novo;
    novo.id = total_livros + 1;  // Gera um ID automático (1, 2, 3...)
    novo.emprestado = 0;        // Todo livro começa disponível

    printf("\n--- CADASTRAR LIVRO ---\n");
    printf("Digite o titulo (sem espacos ou use _): ");
    scanf("%s", novo.titulo);
    
    printf("Digite o autor (sem espacos ou use _): ");
    scanf("%s", novo.autor);
    
// Guarda livro no vetor e aumenta o contador
    biblioteca[total_livros] = novo;
    total_livros++;

    printf("Livro cadastrado com sucesso! ID: %d\n", novo.id);
}

void listar_livros() {
    int i;
    printf("\n--- LISTA DE LIVROS ---\n");
    
    if (total_livros == 0) {
        printf("Nenhum livro cadastrado ainda.\n");
        return;
    }

    for (i = 0; i < total_livros; i++) {
        printf("ID: %d | Titulo: %s | Autor: %s | Status: ", 
               biblioteca[i].id, biblioteca[i].titulo, biblioteca[i].autor);
        
        if (biblioteca[i].emprestado == 0) {
            printf("Disponivel\n");
        } else {
            printf("Emprestado\n");
        }
    }
}

void emprestar_livro() {
    int id_busca, i;
    printf("\n--- EMPRESTAR LIVRO ---\n");
    printf("Digite o ID do livro que deseja emprestar: ");
    scanf("%d", &id_busca);

    for (i = 0; i < total_livros; i++) {
        if (biblioteca[i].id == id_busca) {
            if (biblioteca[i].emprestado == 0) {
                biblioteca[i].emprestado = 1;  // Marca como emprestado
                printf("Sucesso! Voce pegou o livro '%s'.\n", biblioteca[i].titulo);
            } else {
                printf("Aviso: Esse livro ja esta emprestado!\n");
            }
            return;  // Encerra a função pois já achou o livro
        }
    }

    printf("Erro: Livro com ID %d nao encontrado.\n", id_busca);
}

void devolver_livro() {
    int id_busca, i;
    printf("\n--- DEVOLVER LIVRO ---\n");
    printf("Digite o ID do livro que deseja devolver: ");
    scanf("%d", &id_busca);

    for (i = 0; i < total_livros; i++) {
        if (biblioteca[i].id == id_busca) {
            if (biblioteca[i].emprestado == 1) {
                biblioteca[i].emprestado = 0;  // Marca como disponível novamente
                printf("Sucesso! O livro '%s' foi devolvido.\n", biblioteca[i].titulo);
            } else {
                printf("Aviso: Esse livro ja estava na biblioteca.\n");
            }
            return;
        }
    }

    printf("Erro: Livro com ID %d nao encontrado.\n", id_busca);
}

// Função principal (menu)
int main() {
    int opcao = 0;

    while (opcao != 5) {
        printf("\n=== SISTEMA DE BIBLIOTECA ===\n");
        printf("1. Cadastrar Livro\n");
        printf("2. Listar Livros\n");
        printf("3. Emprestar Livro\n");
        printf("4. Devolver Livro\n");
        printf("5. Sair\n");
        printf("Escolha uma opcao: ");
        scanf("%d", &opcao);

        switch (opcao) {
            case 1:
                cadastrar_livro();
                break;
            case 2:
                listar_livros();
                break;
            case 3:
                emprestar_livro();
                break;
            case 4:
                devolver_livro();
                break;
            case 5:
                printf("\nSaindo do sistema... Ate logo!\n");
                break;
            default:
                printf("\nOpcao invalida! Tente novamente.\n");
        }
    }

    return 0;
}

