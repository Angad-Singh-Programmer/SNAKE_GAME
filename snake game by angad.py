import pygame #imports pygame
import time #imports time
import random #imports python
 
pygame.init()#to create the main screen

#the icon in the top corner
icon = pygame.image.load("snake__1.webp")
pygame.display.set_icon(icon)

white = (255, 255, 255)#colors
black = (0, 0, 0)#colors
red = (255, 0, 0)#colors
elctric_blue=(125, 249, 255)#colors
yellow = (255,255,102)#colors
green = (0,255,0)#colors
crimson_pink = (220, 20, 60)#colors
dis_width = 600#width of display
dis_height = 400#height of display
 
dis = pygame.display.set_mode((dis_width, dis_height))#main screen
pygame.display.set_caption('Snake Game by Angad Singh')#name of the game
 
clock = pygame.time.Clock()#clock thing
 
snake_block = 10#wsnake block
snake_speed = 30#snake speed
 
font_style = pygame.font.SysFont("bahnschrift", 25)# the font style
score_font = pygame.font.SysFont("Tekur", 30)#the score font style
 
 
def Your_score(score):#a function to display score
    value = score_font.render("Your Score: " + str(score), True, black)
    dis.blit(value, [1, 0])
 
 
 
def our_snake(snake_block, snake_list):#a function to create the snake
    for x in snake_list:
        pygame.draw.rect(dis, black, [x[0], x[1], snake_block, snake_block])
 
 
def message(msg, color):#a function to create the game ended message
    mesg = font_style.render(msg, True, color)
    dis.blit(mesg, [dis_width / 6, dis_height / 3])
 
 
def gameLoop():#a function to close the game
    game_over = False
    game_close = False
 
    x1 = dis_width / 2#postions of the snake
    y1 = dis_height / 2#postions of the snake
 
    x1_change = 0#to change the postions of the snake
    y1_change = 0#to change the postions of the snake
 
    snake_List = []#to increse the length of the snake
    Length_of_snake = 1#to increse the length of the snake
 
    foodx = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0#to create a porstion of the fruit
    foody = round(random.randrange(0, dis_height - snake_block) / 10.0) * 10.0#to create a porstion of the fruit
    foodz = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0#to create a porstion of the fruit
    foodw = round(random.randrange(0, dis_height - snake_block) / 10.0) * 10.0#to create a porstion of the fruit
    fooda = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0#to create a porstion of the fruit
    foodb = round(random.randrange(0, dis_height - snake_block) / 10.0) * 10.0#to create a porstion of the fruit
    foodc = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0#to create a porstion of the fruit
    foodd = round(random.randrange(0, dis_height - snake_block) / 10.0) * 10.0#to create a porstion of the fruit
 
    while not game_over:#this code will run until the game is over
 
        while game_close == True:#when you lose the game it will come up with a message
            dis.fill(white)
            message("You Lost! Press P-Play Again or Q-Quit", red)
            Your_score(Length_of_snake - 1)
            pygame.display.update()
 
            for event in pygame.event.get():#it is a loop to quit or play a again
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_p:
                        gameLoop()
 
        for event in pygame.event.get():#to control the snakes dirorection
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    x1_change = -snake_block
                    y1_change = 0
                elif event.key == pygame.K_d:
                    x1_change = snake_block
                    y1_change = 0
                elif event.key == pygame.K_w:
                    y1_change = -snake_block
                    x1_change = 0
                elif event.key == pygame.K_s:
                    y1_change = snake_block
                    x1_change = 0
 
        if x1 >= dis_width or x1 < 0 or y1 >= dis_height or y1 < 0:#to create a fruit
            game_close = True
        x1 += x1_change
        y1 += y1_change
        dis.fill(white)
        pygame.draw.rect(dis, green, [foodx, foody, snake_block, snake_block])
        pygame.draw.rect(dis, yellow, [foodz, foodw, snake_block, snake_block])
        pygame.draw.rect(dis, elctric_blue, [fooda, foodb, snake_block, snake_block])
        pygame.draw.rect(dis, crimson_pink, [foodc,foodd, snake_block, snake_block])

        snake_Head = []#it is to increse the lenth of the snake
        snake_Head.append(x1)
        snake_Head.append(y1)
        snake_List.append(snake_Head)
        if len(snake_List) > Length_of_snake:
            del snake_List[0]
 
        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True
 
        our_snake(snake_block, snake_List)
        Your_score(Length_of_snake - 1)
 
        pygame.display.update()
 
        if x1 == foodx and y1 == foody:#to increse the score and snake lenth when snake touches the fruit
            foodx = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0
            foody = round(random.randrange(0, dis_height - snake_block) / 10.0) * 10.0
            Length_of_snake += 2
        
        if x1 == foodz and y1 == foodw:
            foodz = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0
            foodw = round(random.randrange(0, dis_height - snake_block) / 10.0) * 10.0
            Length_of_snake += 1
        
        if x1 == fooda and y1 == foodb:
            fooda = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0
            foodb = round(random.randrange(0, dis_height - snake_block) / 10.0) * 10.0
            Length_of_snake += 3
        if x1 == foodc and y1 == foodd:
            foodc = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0
            foodd = round(random.randrange(0, dis_width - snake_block) / 10.0) *10.0
            Length_of_snake += 5

        clock.tick(snake_speed)
 
    pygame.quit()
    quit()
 
 
gameLoop()