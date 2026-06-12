# Crie a classe Livro, que vai simular a passagem de páginas de um livro, considerando também se o usuário chegou ao fim da leitura.

# Cores ANSI
VERDE = "\033[92m"
AZUL = "\033[94m"
AMARELO = "\033[93m"
VERMELHO = "\033[91m"
RESET = "\033[0m"


class Livro:
    def __init__(self, titulo, total_paginas):
        self.titulo = titulo
        self.total_paginas = total_paginas
        self.pagina_atual = 1

    def mostrar_status(self):
        print(f"\n{AZUL}📖 LIVRO:{RESET} {self.titulo}")
        print(f"{AMARELO}Página atual:{RESET} {self.pagina_atual}")
        print(f"{AMARELO}Total de páginas:{RESET} {self.total_paginas}")

    def avancar_pagina(self):
        if self.pagina_atual < self.total_paginas:
            self.pagina_atual += 1
            print(
                f"{VERDE}➡ Página avançada para {self.pagina_atual}!{RESET}"
            )
        else:
            print(
                f"{VERMELHO}✅ Você terminou a leitura do livro!{RESET}"
            )

    def voltar_pagina(self):
        if self.pagina_atual > 1:
            self.pagina_atual -= 1
            print(
                f"{AZUL}⬅ Voltou para a página {self.pagina_atual}.{RESET}"
            )
        else:
            print(
                f"{VERMELHO}Você já está na primeira página!{RESET}"
            )

    def verificar_fim(self):
        if self.pagina_atual == self.total_paginas:
            print(
                f"{VERDE}🎉 Parabéns! Você chegou ao fim do livro '{self.titulo}'.{RESET}"
            )
        else:
            faltam = self.total_paginas - self.pagina_atual
            print(
                f"{AMARELO}Ainda faltam {faltam} página(s) para terminar a leitura.{RESET}"
            )


# Programa principal
livro = Livro("Python para Iniciantes", 5)

livro.mostrar_status()

livro.avancar_pagina()
livro.avancar_pagina()
livro.verificar_fim()

livro.avancar_pagina()
livro.avancar_pagina()
livro.verificar_fim()

livro.avancar_pagina()  # Tentativa após o fim