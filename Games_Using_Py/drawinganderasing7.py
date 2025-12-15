import pygame

pygame.init()

screen_width = 600

screen_height = 500

screen = pygame.display.set_mode((screen_width, screen_height))

done = False

white = [255, 255, 255]
black = [0, 0, 0]
red = [255, 0, 0]
green = [0, 255, 0]
blue = [0, 0, 255]

left_mouse_down = False
right_mouse_down = False

last_mouse_pos = (0, 0)

erase = False
eraser_size = 20
draw = True
drawing_color = white 

while not done:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            done = True

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                left_mouse_down = True
                last_mouse_pos = pygame.mouse.get_pos()
            
            elif event.button == 3:
                right_mouse_down = True
            else:
                right_mouse_down = False

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            left_mouse_down = False
        
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 3:
            right_mouse_down = False

        elif event.type == pygame.MOUSEMOTION and left_mouse_down:
            draw = True
        
        elif event.type == pygame.MOUSEMOTION and right_mouse_down:
            erase = True
            

    if draw:
        if (0 < last_mouse_pos[0] < screen_width//2) and (0 < last_mouse_pos[1] < screen_height//2):
            drawing_color = red
        elif (screen_width//2 <= last_mouse_pos[0] < screen_width) and (0 < last_mouse_pos[1] < screen_height//2):
            drawing_color = green
        elif (0 < last_mouse_pos[0] < screen_width//2) and (screen_height//2 < last_mouse_pos[1] <= screen_height):
            drawing_color = blue
        else:
            drawing_color = white
        
        pygame.draw.line(screen, drawing_color, last_mouse_pos, pygame.mouse.get_pos(),5)
        last_mouse_pos = pygame.mouse.get_pos()
        draw = False
    
    if erase:
        current_pos = pygame.mouse.get_pos()
        pygame.draw.rect(screen,black,(current_pos[0]-eraser_size//2,current_pos[1]-
                                       eraser_size//2, eraser_size,eraser_size))
        #pygame.draw.line(screen, black, last_mouse_pos, pygame.mouse.get_pos(),5)
        #last_mouse_pos = pygame.mouse.get_pos()
        erase = False

    pygame.display.update()

pygame.quit()