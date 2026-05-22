import pygame
import time

class fighter():
    def __init__(self, x, y):
        self.flip =False
        self.rect = pygame.Rect(x, y, 80, 180) # x, y, largura, altura
        self.vel_y = 0
        self.jump = False
        self.attacking = False
        self.attack_type = 0
        self.helth = 100
        self.image_sprite = [pygame.image.load("projeto game/images/stop ryu 2.png"),#ryu stop
                pygame.image.load("projeto game/images/stop ryu 2.png"),#ryu passo1
                pygame.image.load("projeto game/images/stop ryu 2.png"),#ryu passo2

                pygame.image.load("projeto game/images/ken01png.png"),#ken stop3
                pygame.image.load("projeto game/images/ken01_walk_1.png"),#ken passo1 4
                pygame.image.load("projeto game/images/ken01_walk_2.png"),#ken passo2 5
                pygame.image.load("projeto game/images/ken01_jump_up_01.png"),#ken pulo1 6
                pygame.image.load("projeto game/images/ken01_stand_punsh_far_01.png"),#ken soco 1 7
                pygame.image.load("projeto game/images/ken01_stand_punch_far_02.png"),#ken soco 2 8
                pygame.image.load("projeto game/images/fighters_1.png"),#ryu passo 1 9
                pygame.image.load("projeto game/images/ryu02_walk_02.png"),#ryu passo 2 10 
                pygame.image.load("projeto game/images/ryu02_jump_up_01.png")]#ryu jump 11
        
        self.next_image_idx = 0
        self.n_falses = 0 
        self.count =0
        self.cont1 =0
        self.cont2 =0
        self.cont3 =0
        self.cont4 =0

        self.flag = False

        self.flag1 = False


    def move1(self, janela_largura, janela_altura, surface, target):
        SPEED = 5
        grvidade = 2
        dx = 0
        dy = 0

        key = pygame.key.get_pressed()
        

        
        
        self.n_falses += 1
        
        if self.n_falses >= 15:
            if self.jump == True:
                self.next_image_idx = 6
            self.next_image_idx = 3


          # pulo
            # Só permite pular se não estiver pulando e a tecla 'W' for pressionada
        if key[pygame.K_UP] and self.jump == False:
            self.vel_y = -30
            self.jump = True

        if self.jump == True:


            self.flag = True
            self.next_image_idx = 6

                   
        if self.attacking == False:
            # movimento
            if key[pygame.K_LEFT]:
                dx = -SPEED
                self.n_falses = 0
                if self.next_image_idx == 3 or self.next_image_idx ==5:

                    self.cont1 += 1
                    if self.cont1>15:
                        self.cont2=3
                        self.next_image_idx = 4
                        
                elif self.next_image_idx == 4:
                    self.cont2 +=1
                    if self.cont2>15:
                        self.cont1=3

                        self.next_image_idx =5
                        
                
            if key[pygame.K_RIGHT]:
                dx = SPEED
                self.n_falses = 0
                if self.next_image_idx == 3 or self.next_image_idx ==5:

                    self.cont1 += 1
                    if self.cont1>15:
                        self.cont2=3
                        self.next_image_idx = 4
                        
                elif self.next_image_idx == 4:
                    self.cont2 +=1
                    if self.cont2>15:
                        self.cont1=3

                        self.next_image_idx =5

          
                

            # ataque
            if key[pygame.K_i]:
                self.attack(surface, target)
                if key[pygame.K_i]:
                    self.count = 0
                    self.attack_type = 1
                    self.cont3 +=1
                    
            
                if key[pygame.K_c]:
                    self.count = 0
                    self.attack_type = 2


                    

               
                

            
                


                    

                


            


        # aplica gravidade
        self.vel_y += grvidade
        dy += self.vel_y

        # limite do cenario 
        # Verifica se o jogador está caindo e colide com o chão
        if self.rect.bottom + dy > janela_altura - 110:
            dy = janela_altura - 110 - self.rect.bottom
            self.vel_y = 0
            self.jump = False # ele só será False quando tocar o chão 

            if self.flag == True:
                self.next_image_idx = 3
                self.flag = False

    

        #deixa os players um de frente para o outro
        if target.rect.centerx >self.rect.centerx:
            self.flip =False
        else:
            self.flip =True

        # limite do cenario limites laterais
        if self.rect.left + dx < 0:
            dx = -self.rect.left
        if self.rect.right + dx > janela_largura:
            dx = janela_largura - self.rect.right

        # atualiza player position
        self.rect.x += dx
        self.rect.y += dy
        





    def move(self, janela_largura, janela_altura, surface, target):
        SPEED = 5
        grvidade = 2
        dx = 0
        dy = 0

        key = pygame.key.get_pressed()
        

        
        
        self.n_falses += 1
        
        if self.n_falses >= 10:
            self.next_image_idx = 0

        

        
        


        if self.attacking == False:
            # movimento
            if key[pygame.K_a]:
                dx = -SPEED
                self.n_falses = 0
                if self.next_image_idx == 0 or self.next_image_idx ==10:

                    self.cont1 += 1
                    if self.cont1>15:
                        self.cont2=0
                        self.next_image_idx = 9
                        
                elif self.next_image_idx == 9:
                    self.cont2 +=1
                    if self.cont2>15:
                        self.cont1=3

                        self.next_image_idx =10
                        
                
            if key[pygame.K_d]:
                dx = SPEED
                self.n_falses = 0
                if self.next_image_idx == 0 or self.next_image_idx ==10:

                    self.cont1 += 1
                    if self.cont1>15:
                        self.cont2=0
                        self.next_image_idx = 9
                        
                elif self.next_image_idx == 9:
                    self.cont2 +=1
                    if self.cont2>15:
                        self.cont1=3

                        self.next_image_idx =10

            # pulo
            # Só permite pular se não estiver pulando e a tecla 'W' for pressionada
            if key[pygame.K_w] and self.jump == False:
                self.vel_y = -30
                self.jump = True
                
            if self.jump == True:


                self.flag1 = True
                self.next_image_idx = 11

            # ataque
            if key[pygame.K_r] or key[pygame.K_c]:
                self.attack(surface, target)
                if key[pygame.K_r]:
                    self.count = 0
                    self.attack_type = 1
                    self.next_image_idx = 0
                if key[pygame.K_c]:
                    self.count = 0
                    self.attack_type = 2


            


        # aplica gravidade
        self.vel_y += grvidade
        dy += self.vel_y

        # limite do cenario 
        # Verifica se o jogador está caindo e colide com o chão
        if self.rect.bottom + dy > janela_altura - 110:
            dy = janela_altura - 110 - self.rect.bottom
            self.vel_y = 0
            self.jump = False # ele só será False quando tocar o chão 
            if self.flag1 == True:
                self.next_image_idx = 0
                self.flag1 = False

        #deixa os players um de frente para o outro
        if target.rect.centerx >self.rect.centerx:
            self.flip =False
        else:
            self.flip =True

        # limite do cenario limites laterais
        if self.rect.left + dx < 0:
            dx = -self.rect.left
        if self.rect.right + dx > janela_largura:
            dx = janela_largura - self.rect.right

        # atualiza player position
        self.rect.x += dx
        self.rect.y += dy

    def attack(self, surface, target):
        self.attacking = True
        attacking_rect = pygame.Rect(self.rect.centerx -(2* self.rect.width * self.flip), self.rect.y, 2 * self.rect.width, self.rect.height)
        pygame.draw.rect(surface, (0, 255, 0), attacking_rect)
        if attacking_rect.colliderect(target.rect):
            target.helth -= 10
       
                
            
                
       
            

    def draw(self, surface):
        image=self.image_sprite[self.next_image_idx]
        surface.blit(image,  (self.rect.x,self.rect.y))

        if self.attacking == True:
            self.count+=1
            if self.count >15:
                self.attacking = False
        #pygame.draw.rect(surface, (255, 0, 0), self.rect)