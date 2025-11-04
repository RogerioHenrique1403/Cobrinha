import pygame
from pygame.locals import *
from sys import exit
from random import randint
pygame.init()
largura = 640
altura = 480
x = largura/2 
y = altura/2

x_azul = randint(40, 600)
y_azul = randint(50, 430)

fonte = pygame.font.SysFont('arial', 40, True, True)
pontos = 0

colisao = pygame.mixer.Sound('smw_coin.wav')

tela = pygame.display.set_mode([largura, altura])

relogio = pygame.time.Clock()
pygame.display.set_caption('Aprendendo pygames')

while True:
    mensagem = f'Pontos: {pontos}'
    relogio.tick(15)
    tela.fill((0,0,0))
    texto_format = fonte.render(mensagem, False, (255,255,255))
    
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()
        '''
        if event.type == KEYDOWN:
            if event.key == K_a:
                x = x - 20
            if event.key == K_d:
                x = x + 20        
            if event.key == K_w:
                y = y - 20
            if event.key == K_s:
                y = y + 20'''
    if pygame.key.get_pressed()[K_a]:
        x = x -20
    if pygame.key.get_pressed()[K_d]:
        x = x + 20
    if pygame.key.get_pressed()[K_w]:
        y = y - 20
    if pygame.key.get_pressed()[K_s]:
        y = y + 20    
    ret_vermelho = pygame.draw.rect(tela, [255, 0, 0], [x, y, 40, 50])
    ret_azul = pygame.draw.rect(tela, [0, 255,0], [x_azul,y_azul, 40, 50])
    if ret_vermelho.colliderect(ret_azul):
        x_azul = randint(40, 600) 
        y_azul = randint(50, 430)
        pontos += 1
        colisao.play()
    tela.blit(texto_format, (450, 40))
    pygame.display.update()

    