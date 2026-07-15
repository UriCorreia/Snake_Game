import pygame
from config import LARGURA, ALTURA, TAMANHO_BLOCO, VERDE

class Cobra:
    def __init__(self):
        self.reiniciar()

    def reiniciar(self):
        self.corpo = [
            [LARGURA // 2, ALTURA // 2],
            [(LARGURA // 2) - TAMANHO_BLOCO, ALTURA // 2],
            [(LARGURA // 2) - (2 * TAMANHO_BLOCO), ALTURA // 2]
        ]
        self.velocidade_x = TAMANHO_BLOCO
        self.velocidade_y = 0

    def mudar_direcao(self, tecla):
        if tecla == pygame.K_LEFT and self.velocidade_x == 0:
            self.velocidade_x = -TAMANHO_BLOCO
            self.velocidade_y = 0
        elif tecla == pygame.K_RIGHT and self.velocidade_x == 0:
            self.velocidade_x = TAMANHO_BLOCO
            self.velocidade_y = 0
        elif tecla == pygame.K_UP and self.velocidade_y == 0:
            self.velocidade_x = 0
            self.velocidade_y = -TAMANHO_BLOCO
        elif tecla == pygame.K_DOWN and self.velocidade_y == 0:
            self.velocidade_x = 0
            self.velocidade_y = TAMANHO_BLOCO

    def mover(self, comeu_comida):
        nova_cabeca = [self.corpo[0][0] + self.velocidade_x, self.corpo[0][1] + self.velocidade_y]
        self.corpo.insert(0, nova_cabeca)
        
        if not comeu_comida:
            self.corpo.pop()

    def verificar_colisao(self):
        cabeca = self.corpo[0]
        if cabeca[0] < 0 or cabeca[0] >= LARGURA or cabeca[1] < 0 or cabeca[1] >= ALTURA:
            return True
        if cabeca in self.corpo[1:]:
            return True
        return False

    def desenhar(self, tela):
        for segmento in self.corpo:
            pygame.draw.rect(tela, VERDE, (segmento[0], segmento[1], TAMANHO_BLOCO, TAMANHO_BLOCO))