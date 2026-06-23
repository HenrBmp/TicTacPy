from random import randint


class tabuleiro:
    __TAMANHO_TABULEIRO: int
    __VAZIO = " "                          # deve possuir 1 de comprimento
    __SIMBOLOS_PERMITIDOS = ["O", "X"]     # apenas 2 simbolos permitidos
    __LARGURA_TABULEIRO: int

    def __init__(self, largura: int):
        if (largura < 3):
            raise ValueError("Largura deve ser igual ou maior que 3.")
        
        self.__LARGURA_TABULEIRO = largura
        self.__TAMANHO_TABULEIRO = largura ** 2
        self.resetar()

    def resetar(self):
        self.__posicoes = [self.__VAZIO] * self.__TAMANHO_TABULEIRO
        self.__jogadas_realizadas = 0

    def exibir(self):
        def eh_ultima_casa(casa: int) -> bool:
            return casa == self.__LARGURA_TABULEIRO - 1

        separador = "+" + "---+" * self.__LARGURA_TABULEIRO
        separador_sem_hifen = separador.replace("-", " ")

        print(separador_sem_hifen)
        for i in range(self.__LARGURA_TABULEIRO):
            linha = " " * 2

            for cell in range(self.__LARGURA_TABULEIRO):
                linha += str(self.__posicoes[cell + self.__LARGURA_TABULEIRO * i]) + (
                    " | " if not eh_ultima_casa(cell) else ""
                )

            print(linha)
            if eh_ultima_casa(i):
                print(separador_sem_hifen)
            else:
                print(separador)

    def tentar_jogada(self, posicao: int | str, jogada: str) -> bool:
        if not self.validar_posicao(posicao):
            print(
                f"Posição inválida. Deve ser um inteiro de 0 à {self.__TAMANHO_TABULEIRO-1}. Recebido {type(posicao)} {posicao}."
            )
            return False

        if not self.validar_simbolo(jogada):
            print(
                f"Simbolo da jogada inválido. Esperado {self.__SIMBOLOS_PERMITIDOS[0]} ou {self.__SIMBOLOS_PERMITIDOS[1]}. Recebido {jogada}."
            )
            return False

        if not self.verificar_posicao_vazia(posicao):
            print(f"A posição selecionada ({posicao}) já está ocupada.")
            return False

        self.__posicoes[int(posicao)] = jogada
        self.__jogadas_realizadas += 1
        return True

    def validar_simbolo(self, simbolo: str) -> bool:
        return simbolo in self.__SIMBOLOS_PERMITIDOS

    def validar_posicao(self, posicao) -> bool:
        try:
            return 0 <= int(posicao) < self.__TAMANHO_TABULEIRO
        except:
            return False

    def verificar_posicao_vazia(self, posicao):
        return self.__posicoes[int(posicao)] == self.__VAZIO

    def get_jogadas_realizadas(self) -> int:
        return self.__jogadas_realizadas

    def get_posicoes(self):
        return self.__posicoes.copy()

    def get_simbolos(self):
        return self.__SIMBOLOS_PERMITIDOS.copy()

    def get_tamanho_tabuleiro(self):
        return self.__TAMANHO_TABULEIRO

    def __len__(self):
        return self.__TAMANHO_TABULEIRO

    def verificar_vitoria(self) -> str | None:
        def esta_preenchida(sequencias_de_simbolos: list[list[str]], simbolo: str) -> bool:
            """Verifica se alguma das listas em sequencias_de_simbolos esta preenchida completamente pelo simbolo"""
            for sequencia in sequencias_de_simbolos:
                if sequencia.count(simbolo) == len(sequencia):
                    return True
            return False
        
        [simbolo_o, simbolo_x] = self.__SIMBOLOS_PERMITIDOS
        
        largura_menos_1 = self.__LARGURA_TABULEIRO - 1
        diagonal1 = self.__posicoes[:: self.__LARGURA_TABULEIRO + 1]
        diagonal2 = self.__posicoes[largura_menos_1 : -1 : largura_menos_1]
        
        if esta_preenchida([diagonal1, diagonal2], simbolo_x):
            return simbolo_x
            
        if esta_preenchida([diagonal1, diagonal2], simbolo_o):
            return simbolo_o
        
        for i in range(self.__LARGURA_TABULEIRO):
            linha = self.__posicoes[
                i * self.__LARGURA_TABULEIRO : (i + 1) * self.__LARGURA_TABULEIRO
            ]
            coluna = self.__posicoes[i :: self.__LARGURA_TABULEIRO]
            
            if esta_preenchida([linha, coluna], simbolo_x):
                return simbolo_x
                
            if esta_preenchida([linha, coluna], simbolo_o):
                return simbolo_o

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
        """Retorna um booleano que indica se o jogador deseja jogar novamente."""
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
        for jogador_placar in self.jogadores.values():
            print(f"{str(jogador_placar)}: {jogador_placar.get_pontuacao()} pontos")
            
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
        

jogo_da_velha = jogo()
jogo_da_velha.setup()