# 📚 Sistema de Biblioteca

Um sistema de biblioteca de linha de comando para cadastrar, listar, buscar e excluir livros. Os dados ficam salvos em um arquivo de texto, então nada se perde quando o programa é fechado.

A graça deste projeto: **o mesmo programa foi escrito em três linguagens (Python, Java e C)**, com o mesmo menu, as mesmas regras e o mesmo formato de arquivo. É uma boa forma de comparar como cada linguagem resolve o mesmo problema.

---

## O que o programa faz

Ao abrir, você vê este menu:

```
=== MENU BIBLIOTECA ===
1 - Cadastrar livro
2 - Listar livros
3 - Buscar livros
4 - Excluir livro
5 - Sair
```

- **Cadastrar:** pede ID, título, autor e ano de publicação.
- **Listar:** mostra todos os livros cadastrados.
- **Buscar:** por ID ou por título (basta digitar um pedaço do título; maiúsculas e minúsculas não importam).
- **Excluir:** por ID, por título ou por autor. Se a busca achar vários livros, você escolhe quais apagar (IDs separados por vírgula), digita `TODOS` para apagar todos ou `C` para cancelar. Se achar só um, o programa pede confirmação (S/N).

Exemplo de como um livro aparece na tela:

```
ID: 123 | Título: Cauda Longa | Autor: Chris Anderson | Ano: 2006
ID: 456 | Título: Cauda Longa | Autor: Chris Anderson | Ano: 2010 | Versão: 2º
```

---

## Regras que o programa aplica

**ID**
- Só números, com no mínimo 3 dígitos e sem começar com zero (ex.: `123`, `5656`).
- Não pode repetir um ID que já existe.

**Versões e duplicidade**
- Se você cadastra um livro com o mesmo título e autor de outro já existente, o programa pede a **versão** (aceita `2`, `2º` ou `2°` e sempre guarda como `2º`).
- Livro sem versão informada é tratado como `1º` na comparação.
- Se título, autor, ano **e** versão forem idênticos a um livro existente, o cadastro é recusado e recomeça desde o ID.

**Entradas**
- Campos vazios são rejeitados ("Campo obrigatório!") e o programa pergunta de novo.
- Tabulações e quebras de linha digitadas no texto são trocadas por espaço, para não quebrar o arquivo.

---

## Onde os dados ficam

Tudo é gravado em `livros.txt`, na pasta de onde o programa é executado, uma linha por livro, com campos separados por **tabulação**:

```
id <TAB> título <TAB> autor <TAB> ano <TAB> versão
```

A versão é opcional (a coluna fica vazia). O arquivo é lido ao iniciar e regravado a cada cadastro ou exclusão. Se ele não existir, o programa começa com a biblioteca vazia.

Como cada versão do projeto fica na sua própria pasta, o `livros.txt` de cada uma é independente. As pastas `PG_3` e `PG_04` já têm um `livros.txt` com dados cadastrados; nas demais, o arquivo é criado na primeira vez que você cadastrar um livro.

---

## As versões do projeto

Cada versão mora na sua própria pasta, numerada na ordem dos paradigmas:

| Pasta | Linguagem | Arquivos | Estilo |
|---|---|---|---|
| `PG_1` | **Python (estruturado)** | `python estruturado.py` | Tudo em um arquivo só, com funções e dicionários, sem classes |
| `PG_2` | **C** | `Biblioteca.c` (e o executável `Biblioteca.exe`) | Um arquivo só, com `struct`, vetor fixo e funções |
| `PG_3` | **Python (orientado a objetos)** | `main.py`, `biblioteca.py`, `livro.py` | Classes `Livro` e `Biblioteca`; o `main.py` cuida do menu e das entradas |
| `PG_04` | **Java (orientado a objetos)** | `Main.java`, `Biblioteca.java`, `Livro.java` | Mesma divisão do Python OO, com getters e `ArrayList` |

## Estrutura da pasta

```
paradigimas-main/
├── .vscode/                     # Configurações do editor
├── PG_1/                        # Python estruturado
│   └── python estruturado.py
├── PG_2/                        # C
│   ├── Biblioteca.c             # Programa completo
│   └── Biblioteca.exe           # Executável do programa em C
├── PG_3/                        # Python orientado a objetos
│   ├── __pycache__/             # Gerada automaticamente pelo Python
│   ├── biblioteca.py            # Regras e arquivo
│   ├── livro.py                 # Classe Livro
│   ├── livros.txt               # Dados (criado/atualizado pelo programa)
│   └── main.py                  # Menu e entradas
├── PG_04/                       # Java orientado a objetos
│   ├── Biblioteca.java          # Regras e arquivo
│   ├── Livro.java               # Classe Livro
│   ├── livros.txt               # Dados (criado/atualizado pelo programa)
│   └── Main.java                # Menu e entradas
├── dados_biblioteca.json        # Dados em JSON
├── LEIA-ME.md                   # Documentação
├── livros.txt                   # Dados (criado/atualizado pelo programa)
└── README.md                    # Este arquivo
```

---