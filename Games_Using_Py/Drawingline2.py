import pygame
pygame.init()
screen_width = 600
screen_height = 500

screen = pygame.display.set_mode((screen_width, screen_height))

done = False 

white = [255,255,255]
black = [0,0,0]
red = [255,0,0]

while not done:
    events = pygame.event.get()
    for event in events :
        if event.type == pygame.QUIT:
            done = True

    #Horizontal Line
    for width in range(200,400):
        screen.set_at((width,100),red)
    
    #Vertical Line 
    for height in range(200,400):
        screen.set_at((500,height),white)
    
    pygame.display.update()

pygame.quit()

