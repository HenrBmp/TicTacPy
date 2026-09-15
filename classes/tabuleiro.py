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


