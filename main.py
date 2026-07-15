import pygame
import sys
from config import LARGURA, ALTURA, VERMELHO, PRETO, BRANCO
from models.Cobra import Cobra
from models.Comida import Comida

# Inicializa o Pygame
pygame.init()

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Jogo da Cobrinha")
relogio = pygame.time.Clock()

fonte_texto = pygame.font.SysFont("arial", 25)
fonte_placar = pygame.font.SysFont("arial", 20, bold=True)

cobra = Cobra()
comida = Comida()

pontos = 0
fim_de_jogo = False
rodando = True

def reiniciar_jogo():
    global pontos, fim_de_jogo
    cobra.reiniciar()
    comida.gerar_nova_posicao()
    pontos = 0
    fim_de_jogo = False

while rodando:
    
    while fim_de_jogo:
        tela.fill(PRETO)
        
        mensagem_perdeu = fonte_texto.render("Você Perdeu!", True, VERMELHO)
        mensagem_pontos = fonte_texto.render(f"Pontuação Final: {pontos} pontos", True, BRANCO)
        mensagem_opcoes = fonte_texto.render("Pressione R para Reiniciar ou Q para Sair", True, BRANCO)
        
        tela.blit(mensagem_perdeu, (LARGURA // 2 - 80, ALTURA // 2 - 60))
        tela.blit(mensagem_pontos, (LARGURA // 2 - 130, ALTURA // 2 - 10))
        tela.blit(mensagem_opcoes, (LARGURA // 2 - 200, ALTURA // 2 + 40))
        
        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                fim_de_jogo = False
                rodando = False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_q:
                    fim_de_jogo = False
                    rodando = False
                if evento.key == pygame.K_r:
                    reiniciar_jogo()

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.KEYDOWN:
            cobra.mudar_direcao(evento.key)

    comeu_comida = (cobra.corpo[0] == comida.posicao)
    
    if comeu_comida:
        comida.gerar_nova_posicao()
        pontos += 10

    cobra.mover(comeu_comida)

    if cobra.verificar_colisao():
        fim_de_jogo = True

    tela.fill(PRETO)

    comida.desenhar(tela)
    cobra.desenhar(tela)

    texto_placar = fonte_placar.render(f"PONTOS: {pontos}", True, BRANCO)
    tela.blit(texto_placar, (10, 10))

    pygame.display.update()
    relogio.tick(10)

pygame.quit()
sys.exit()