"""
Define o funcionamento da interface e as lógica externas ao tabuleiro, como sistema de turnos
"""

from tabuleiro import tabuleiro
from jogador import jogador
from random import randint

class jogo:
    __tab: tabuleiro
    jogadores: dict[str, jogador] = {}

    def separador(self):
        print("------------------------")

    def setup(self):
        while True:
            tamanho_tabuleiro: int
            try:
                tamanho_tabuleiro = int(input("Insira a largura do tabuleiro (padrão 3): "))
            except EOFError:
                tamanho_tabuleiro = 3
            except:
                print("Largura do tabuleiro deve ser um número inteiro igual ou maior que 3.")
                continue
            self.__tab = tabuleiro(tamanho_tabuleiro)
            break

        [simbolo_o, simbolo_x] = self.__tab.get_simbolos()
        
        while True:
            nome_o = input(f"Insira o nome do jogador {simbolo_o}: ")
            if len(nome_o) > 0:
                jogador_o = jogador(nome_o, simbolo_o)
                self.jogadores.update({simbolo_o: jogador_o})
                break
            print("O nome não pode estar vazio.")

        while True:
            nome_x = input(f"Insira o nome do jogador {simbolo_x}: ")
            if len(nome_x) > 0:
                jogador_x = jogador(nome_x, simbolo_x)
                self.jogadores.update({simbolo_x: jogador_x})
                break
            print("O nome não pode estar vazio.")
            
        while True:
            try:
                primeira_jogada: str
                
                print("Quem vai começar?")
                print(f"[1] {str(self.jogadores[simbolo_o])}")
                print(f"[2] {str(self.jogadores[simbolo_x])}")
                print("[3] Aleatório")
                entrada_usuario: int
                try:
                    entrada_usuario = int(input())
                except EOFError:
                    entrada_usuario = 3
                
                if entrada_usuario == 1:
                    primeira_jogada = simbolo_o
                elif entrada_usuario == 2:
                    primeira_jogada = simbolo_x
                elif entrada_usuario == 3:
                    simbolo_aleatorio = simbolo_o if randint(1, 2) % 2 == 0 else simbolo_x
                    primeira_jogada = simbolo_aleatorio
                else:
                    raise ValueError
                
                self.__iterador_simbolos = self.generator_jogada(primeira_jogada)
                break
            except:
                print("Entrada inválida, insira uma das opções.")

        while True:
            if not self.iniciar(): break

    def iniciar(self)-> bool:
        """Retorna um booleano que indica se o jogador deseja jogar novamente"""
        simbolo_atual = next(self.__iterador_simbolos)
        self.__tab.exibir()
        self.separador()
        while self.__tab.get_jogadas_realizadas() < len(self.__tab):
            print(f"Vez do {str(self.jogadores[simbolo_atual])}")
            while True:
                posicao = input("Escolha a posição: ")
                if self.__tab.tentar_jogada(posicao, simbolo_atual):
                    simbolo_atual = next(self.__iterador_simbolos)
                    break
                
            self.__tab.exibir()
            self.separador()

            simbolo_vencedor = self.__tab.verificar_vitoria()
            if simbolo_vencedor:
                vencedor = self.jogadores[simbolo_vencedor]
                print(f"{str(vencedor)} ganhou!")
                vencedor.ganhou()
                break
        else:
            print("Empate")

        print("Pontuação:")
        for jogador in self.jogadores.values():
            print(f"{jogador}: {jogador.get_pontuacao()} pontos")
            
        while True:
            jogar_novamente: str
            try:
                jogar_novamente = input("Deseja jogador novamente (s/n)? ").lower()
            except EOFError:
                return False
            if jogar_novamente == "s":
                self.__tab.resetar()
                return True
            elif jogar_novamente == "n":
                return False
            else:
                print('Responda com "s" ou "n"')
                     
                
    def generator_jogada(self, primeiro: str):
        simbolos = self.__tab.get_simbolos()
        if not self.__tab.validar_simbolo(primeiro):
            raise ValueError(
                f"Simbolo para primeira jogada inválido. Esperado {simbolos[0]} ou {simbolos[1]}, recebido {primeiro}."
            )
        simbolos.remove(primeiro)
        [segundo] = simbolos
        while True:
            yield primeiro
            yield segundo
 
