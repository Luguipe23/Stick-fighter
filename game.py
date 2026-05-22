#importa a biblioteca pygame
import pygame
from fighter import fighter


#define o tamanho da janela
janela_altura= 600
janela_largura= 800
janela= pygame.display.set_mode((janela_largura , janela_altura))

#define o nome do jogo
pygame.display.set_caption('stick fighther')

#define o fps do jogo
clock = pygame.time.Clock()
fps = 60


#define cor das barras de vida
YELLOW = (255, 255 ,0)
RED =(255,0,0)
WHITE =(255,255,255)


#define cenario
cenario = pygame.image.load("projeto game/images/cenario luta.jpg").convert_alpha()


#define funçao desenhar cenario
def drawn_cenario():
    scaled_cenario= pygame.transform.scale(cenario,(janela_largura ,janela_altura))
    janela.blit(scaled_cenario,(0,0))


#desenha barras de vida
def drawn_health_bar(health,x,y):
    ratio = health /100
    pygame.draw.rect(janela,WHITE,(x-5,y-5,310,40))#desenha a borda da barra de vida
    pygame.draw.rect(janela,RED,(x,y,300,30))#desenha a barra de vida perdida
    pygame.draw.rect(janela,YELLOW,(x,y,300 * ratio,30)) #desenha a barra de vida que altera o tamanho 


#define posição dos personagens
fighter_1 = fighter(200, 410)
fighter_2 = fighter(500,310)


rum = True
   

#mantem a janela aberta
while rum:

    clock.tick(fps)


    #executa a funçao de desenhar o cenario
    drawn_cenario()

    drawn_health_bar(fighter_1.helth,10,20)
    drawn_health_bar(fighter_2.helth,490,20)


    #mover fihters
    fighter_1.move(janela_largura, janela_altura, janela, fighter_2 )

    fighter_2.move1(janela_largura, janela_altura, janela, fighter_1)



    for Events in pygame.event.get():

        #fecha a janela se clicar no X
        if Events.type == pygame.QUIT:
            rum = False



    #desenha os personagens
    fighter_1.draw(janela)
    fighter_2.draw(janela)
    #atualiza a exibição na tela
    pygame.display.update()

pygame.quit()