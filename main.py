import math
import random

class tabuleiro:
	__TAMANHO_TABULEIRO = 9
	"""__TAMANHO_TABULEIRO deve ser quadrado perfeito"""
	__VAZIO = " "
	__SIMBOLOS_PERMITIDOS = ["O", "X"]
	__LARGURA_TABULEIRO = int(math.sqrt(__TAMANHO_TABULEIRO))

	def __init__(self):
		self.__posicoes = [self.__VAZIO] * self.__TAMANHO_TABULEIRO
		self.__jogadas_realizadas = 0

	def resetar(self):
		self.__posicoes = [self.__VAZIO] * self.__TAMANHO_TABULEIRO

	def exibir(self):		
		separador = "+" + "---+"*self.__LARGURA_TABULEIRO
		separador_sem_hifen = separador.replace("-", " ")

		print(separador_sem_hifen)
		for i in range(self.__LARGURA_TABULEIRO):
			linha = " "*2

			for cell in range(self.__LARGURA_TABULEIRO):
				linha += str(self.__posicoes[cell+self.__LARGURA_TABULEIRO*i]) + (" | " if not self.__is_last_cell(cell) else "")
			
			print(linha)
			if self.__is_last_cell(i): print(separador_sem_hifen)
			else: print(separador)

	def tentar_jogada(self, posicao: int|str, jogada: str) -> bool:
		if not self.validar_posicao(posicao):
			print(f"Posição inválida. Deve ser um inteiro de 0 à 8. Recebido {type(posicao)} {posicao}.")
			return False
		
		if not self.validar_simbolo(jogada):
			print(f"Simbolo da jogada inválido. Esperado {self.__SIMBOLOS_PERMITIDOS[0]} ou {self.__SIMBOLOS_PERMITIDOS[0]}. Recebido {jogada}.")
			return False
		
		if not self.verificar_posicao_vazia(posicao):
			print(f"A posição selecionada ({posicao}) já está ocupada.")
			return False
		
		self.__posicoes[int(posicao)] = jogada
		self.__jogadas_realizadas += 1
		return True
	
	def __is_last_cell(self, casa: int) -> bool:
		return casa == self.__LARGURA_TABULEIRO-1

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
		
	def generator_jogada(self, primeiro: str):
		if not self.validar_simbolo(primeiro): raise ValueError(f"Simbolo para primeira jogada inválido. Esperado {self.__SIMBOLOS_PERMITIDOS[0]} ou {self.__SIMBOLOS_PERMITIDOS[0]}, recebido {primeiro}.")
		simbolos = self.__SIMBOLOS_PERMITIDOS.copy()
		simbolos.remove(primeiro)
		[segundo] = simbolos
		while True:
			yield primeiro
			yield segundo
			
	def verificar_vitoria(self) -> str|None:
		simbolo1 = self.__SIMBOLOS_PERMITIDOS[0]
		simbolo2 = self.__SIMBOLOS_PERMITIDOS[1]
		for i in range(self.__LARGURA_TABULEIRO):
			linha = self.__posicoes[i*self.__LARGURA_TABULEIRO : (i+1)*self.__LARGURA_TABULEIRO]
			coluna = self.__posicoes[::self.__LARGURA_TABULEIRO]
			
			if (linha.count(simbolo1) or coluna.count(simbolo1)) == self.__LARGURA_TABULEIRO: return simbolo1
			if (linha.count(simbolo2) or coluna.count(simbolo2)) == self.__LARGURA_TABULEIRO: return simbolo2

tab = tabuleiro()

simbolos_possiveis = tab.get_simbolos()

simbolo_aleatorio = simbolos_possiveis[0] if random.randint(1, 2) % 2 == 0 else simbolos_possiveis[1]
iterador_simbolos = tab.generator_jogada(simbolo_aleatorio)

simbolo = next(iterador_simbolos)
while tab.get_jogadas_realizadas() < tab.get_tamanho_tabuleiro():
	tab.exibir()
	
	simbolo_vencedor = tab.verificar_vitoria()
	if simbolo_vencedor == simbolos_possiveis[0]:
		print(f"{simbolos_possiveis[0]} ganhou!")
		break
	elif simbolo_vencedor == simbolos_possiveis[1]:
		print(f"{simbolos_possiveis[1]} ganhou!")
		break
	
	print(f"Vez do {simbolo}.")
	posicao = input("Escolha a posição: ")
	if tab.tentar_jogada(posicao, simbolo):
		simbolo = next(iterador_simbolos)
	print("------------------------")
else: print("Empate!")