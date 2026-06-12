# 📚 Simulador de Livro em Python

Este projeto foi desenvolvido em Python utilizando Programação Orientada a Objetos (POO).

O objetivo é simular a leitura de um livro, permitindo avançar e voltar páginas, além de verificar quando o leitor chegou ao final da leitura.

## 🚀 Funcionalidades

- Criar um livro com título e quantidade de páginas.
- Exibir informações do livro.
- Avançar páginas.
- Voltar páginas.
- Verificar quantas páginas faltam para concluir a leitura.
- Informar quando o usuário chega ao fim do livro.
- Exibir mensagens coloridas no terminal usando códigos ANSI.

## 📂 Estrutura do Projeto

```bash
📁 simulador-livro
│
├── main.py
└── README.md
```

## 🛠️ Tecnologias Utilizadas

- Python 3
- Programação Orientada a Objetos (POO)

## 📖 Classe Livro

A classe `Livro` possui os seguintes atributos:

| Atributo | Descrição |
|-----------|-----------|
| titulo | Nome do livro |
| total_paginas | Quantidade total de páginas |
| pagina_atual | Página atual da leitura |

### Métodos

#### mostrar_status()

Exibe:
- Título do livro
- Página atual
- Total de páginas

#### avancar_pagina()

Avança para a próxima página do livro.

Caso o usuário esteja na última página, uma mensagem informa que a leitura foi concluída.

#### voltar_pagina()

Retorna para a página anterior.

Caso o usuário esteja na primeira página, uma mensagem de aviso é exibida.

#### verificar_fim()

Verifica se o leitor chegou ao final do livro.

- Se chegou ao final: exibe uma mensagem de conclusão.
- Caso contrário: informa quantas páginas faltam.

## ▶️ Exemplo de Uso

```python
livro = Livro("Python para Iniciantes", 5)

livro.mostrar_status()

livro.avancar_pagina()
livro.avancar_pagina()
livro.verificar_fim()

livro.avancar_pagina()
livro.avancar_pagina()
livro.verificar_fim()

livro.avancar_pagina()
```

## 💻 Saída Esperada

```text
📖 LIVRO: Python para Iniciantes
Página atual: 1
Total de páginas: 5

➡ Página avançada para 2!
➡ Página avançada para 3!

Ainda faltam 2 página(s) para terminar a leitura.

➡ Página avançada para 4!
➡ Página avançada para 5!

🎉 Parabéns! Você chegou ao fim do livro 'Python para Iniciantes'.

✅ Você terminou a leitura do livro!
```

## 🎯 Conceitos Praticados

- Classes e Objetos
- Métodos
- Construtor (`__init__`)
- Atributos de instância
- Condicionais (`if/else`)
- Manipulação de estado de objetos
- Mensagens coloridas no terminal

## 👨‍💻 Autor

Matheus Lopes

GitHub: https://github.com/Matheus-lopes20