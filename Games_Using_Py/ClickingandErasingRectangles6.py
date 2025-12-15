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
        elif event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1: #Left click
                current_pos = pygame.mouse.get_pos()
                pygame.draw.rect(screen,white,(current_pos[0],current_pos[1],20,20))
                clicked_points.append(current_pos)

            #elif event.button == 3: #Right Click
                #screen.fill(black) # fills the whole screen with black. i.e clears the screen. 

            else: # all other clicks, 2 for middle scroll button, 3 for right click. Try it using elif. 
                #screen.fill(black)
                for i in clicked_points:
                    pygame.draw.rect(screen,black,(i[0],i[1],20,20))
                clicked_points.clear()
    
    #print(clicked_points)
    #Update
    pygame.display.update()
pygame.quit()
