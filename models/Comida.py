import random
import pygame
from config import *

# COR_VERMELHO = (255, 0, 0)
# COR_AMARELO = (255, 255, 0)

class Comida:
    def __init__(self):
        self.posicao = [0, 0]
        self.cor = VERMELHO
        self.gerar_nova_posicao()

    def gerar_nova_posicao(self):
        x = random.randint(0, (LARGURA - TAMANHO_BLOCO) // TAMANHO_BLOCO) * TAMANHO_BLOCO
        y = random.randint(0, (ALTURA - TAMANHO_BLOCO) // TAMANHO_BLOCO) * TAMANHO_BLOCO
        self.posicao = [x, y]
        self.cor = self.definir_cor_aleatoria()

    def definir_cor_aleatoria(self):
        alterar = random.randint(0, 9)
        if alterar <= 5:
            return VERMELHO
        else:
            return AMARELO

    def desenhar(self, tela):
        pygame.draw.rect(tela, self.cor, (self.posicao[0], self.posicao[1], TAMANHO_BLOCO, TAMANHO_BLOCO))