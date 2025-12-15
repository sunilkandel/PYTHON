import pygame

pygame.init()
screen_width = 600
screen_height = 500

screen = pygame.display.set_mode((screen_width, screen_height))

done = False 

white = [255,255,255]
black = [0,0,0]
red = [255,0,0]

current_pos = (100,200)
clicked_points = []

while not done:
    # # #Event handling
    events = pygame.event.get()
    for event in events :
        if event.type == pygame.QUIT:
            done = True
        elif event.type == pygame.MOUSEBUTTONDOWN: #Mouse Clicked
            if event.button == 1: #Left click
                current_pos = pygame.mouse.get_pos()
                pygame.draw.rect(screen,white,(current_pos[0],current_pos[1],20,20))
                #This function rect() inside DRAW module which is again inside PYGAME module 
                # draws rectangle according to provided arguments. Put the cursor on top of 
                #the function like I showed you guys in class to see the details. 
                
    #Update screen
    pygame.display.update()
pygame.quit()
