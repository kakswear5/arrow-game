import pygame
from  pygame.locals import *
from time import *

pygame.init()

screen=pygame.display.set_mode((700,700))
player_x = 350
player_y = 350
keys =[False,False,False,False]
player = pygame.image.load("rocket.png")
bg=pygame.image.load("bg.jpeg")
background= pygame.transform.scale(bg,(700,700))


while player_y < 700:
    screen.blit(background,(0,0))
    screen.blit(player, (player_x,player_y))

    for event in pygame.event.get():
      if event.type == pygame.QUIT:
          pygame.quit()
          exit(0)

      if event.type == pygame.KEYDOWN:
          if event.key == K_UP:
            keys[0]=True
          elif event.key==K_LEFT:
            keys[1]=True
          elif event.key==K_DOWN:
            keys[2]=True
          elif event.key==K_RIGHT:
            keys[3]=True


      if event.type == pygame.KEYUP:
          if event.key==pygame.K_UP:
            keys[0]= False
          elif event.key==pygame.K_LEFT:
            keys[1]= False
          elif event.key==pygame.K_DOWN:
            keys[2]= False
          elif event.key==pygame.K_RIGHT:
            keys[3]= False

    if keys[0]:
        if player_y> 0:
            player_y -= 4
    elif keys[2]:
        if player_y <650:
            player_y += 4
    elif keys[1]:
        if player_x> 0:
            player_x -= 4
    elif keys[3]:
        if player_x <650:
            player_x += 4 

    player_y += 2
    pygame.display.update()
    sleep(0.05)    


print("Over")


       







    
   

    

