"""
Define as informações do jogador
"""

class jogador:
    __pontuacao = 0
    
    def __init__(self, nome, simbolo):
        self.nome = nome
        self.simbolo = simbolo

    def __str__(self):
        return f"{self.nome} ({self.simbolo})"

    def ganhou(self):
        self.__pontuacao += 1

    def get_pontuacao(self):
        return self.__pontuacao
