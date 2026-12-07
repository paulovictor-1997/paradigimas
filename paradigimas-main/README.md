# Sistema de Gerenciamento de Biblioteca

## Como compilar e executar

| Versão | Pasta | Compilar | Executar |
|---|---|---|---|
| C (estruturado) | `c/` | `gcc biblioteca.c -o biblioteca -Wall` | `./biblioteca` (Windows: `biblioteca.exe`) |
| Python (estruturado) | `python_estruturado/` | não precisa | `python biblioteca_estruturado.py` |
| Python (OO) | `python_oo/` | não precisa | `python biblioteca_oo.py` |
| Java (OO) | `java/` | `javac *.java` | `java Main` |

Requisitos: GCC, Python 3.8+ e JDK 11+.
Os quatro programas usam o mesmo formato de arquivo (`livros.txt` e `usuarios.txt`), criados na pasta onde o programa é executado.

## Regras de negócio

| Tipo | Prazo | Multa por dia de atraso |
|---|---|---|
| Aluno | 7 dias | R$ 1,00 |
| Professor | 15 dias | R$ 0,50 |

Na devolução, o programa pergunta quantos dias o livro ficou emprestado (isso permite simular atraso sem esperar).

## Roteiro de testes (executar nas 4 versões e capturar as telas)

Antes: opção 2 para cadastrar Ana (cód. 1, tipo 1) e Carlos (cód. 2, tipo 2); opção 1 para cadastrar os livros 1 e 2.

| Nº | Teste | Como fazer | Resultado esperado |
|---|---|---|---|
| 1 | Cadastrar livro | Opção 1, depois opção 3 | Livro aparece como "Disponivel" |
| 2 | Emprestar livro disponível | Opção 5: livro 1, usuário 1 | "Emprestimo realizado! ... Prazo: 7 dias." |
| 3 | Emprestar livro já emprestado | Opção 5: livro 1, usuário 2 | "Erro: o livro ja esta emprestado." |
| 4 | Devolver com atraso (aluno) | Opção 6: livro 1, 12 dias | "Atraso de 5 dia(s). Multa: R$ 5.00" |
| 5 | Devolver com atraso (professor) | Emprestar livro 2 ao usuário 2; opção 6: 20 dias | "Atraso de 5 dia(s). Multa: R$ 2.50" |
| 6 | Buscar livro inexistente | Opção 4 → 1 → código 99 | "Livro nao encontrado." |
| 7 | Persistência | Opção 0 e executar de novo | "Dados carregados: ..." |
