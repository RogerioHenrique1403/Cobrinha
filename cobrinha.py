import pygame
from pygame.locals import *
from sys import exit
from random import randint

pygame.init()
largura = 640
comprimento = 480
x_cobra = largura // 2
y_cobra = comprimento // 2

velocidade = 15
x_controle = velocidade
y_controle = 0

pontos = 0
fonte = pygame.font.SysFont('arial', 40, True, True)

comida_x = randint(20, 620) // 20 * 20
comida_y = randint(20, 460) // 20 * 20

colisao = pygame.mixer.Sound('smw_coin.wav')

relogio = pygame.time.Clock()
tela = pygame.display.set_mode([largura, comprimento])
pygame.display.set_caption('Cobrinha')

lista_cobra = []
comprimento_inicial = 1

def aumento_cobra(lista_cobra):
    for XeY in lista_cobra:
        pygame.draw.rect(tela, (0,255,0), (XeY[0], XeY[1], 20, 20))

while True:
    relogio.tick(12)
    tela.fill((0,0,0))
    mensagem = f'Pontos: {pontos}'
    texto_format = fonte.render(mensagem, True, (255,255,255))
    tela.blit(texto_format, (400, 20))

    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()
        if event.type == KEYDOWN:
            if event.key == K_a and x_controle == 0:  
                x_controle = -velocidade
                y_controle = 0
            if event.key == K_d and x_controle == 0:  
                x_controle = velocidade
                y_controle = 0
            if event.key == K_w and y_controle == 0:  
                y_controle = -velocidade
                x_controle = 0
            if event.key == K_s and y_controle == 0:  
                y_controle = velocidade
                x_controle = 0
            
            if event.key == K_LEFT and x_controle == 0:  
                x_controle = -velocidade
                y_controle = 0
            if event.key == K_RIGHT and x_controle == 0:  
                x_controle = velocidade
                y_controle = 0
            if event.key == K_UP and y_controle == 0:  
                y_controle = -velocidade
                x_controle = 0
            if event.key == K_DOWN and y_controle == 0:  
                y_controle = velocidade
                x_controle = 0

    x_cobra += x_controle
    y_cobra += y_controle


    cobra = pygame.draw.rect(tela, (0,255,0), (x_cobra, y_cobra, 20, 20))
    comida = pygame.draw.rect(tela, (255,0,0), (comida_x, comida_y, 20, 20))

    if cobra.colliderect(comida):
        pontos += 1
        colisao.play()
        comida_x = randint(20, 620) // 20 * 20
        comida_y = randint(20, 460) // 20 * 20
        comprimento_inicial += 1

    lista_cabeca = []
    lista_cabeca.append(x_cobra)
    lista_cabeca.append(y_cobra)
    lista_cobra.append(lista_cabeca)

    if len(lista_cobra) > comprimento_inicial:
        del lista_cobra[0]

    aumento_cobra(lista_cobra)
    if x_cobra < 0 or x_cobra >= largura or y_cobra < 0 or y_cobra >= comprimento:
        print("Game Over: saiu da tela!")
        pygame.quit()
        exit()

    if lista_cobra.count(lista_cabeca) > 1:
        print("Game Over: bateu em si mesma!")
        pygame.quit()
        exit()

    pygame.display.update()