import pygame
import random
import os

pygame.mixer.init()

pygame.init()

# Colors
white = (255, 255, 255)
red = (255, 0, 0)
black = (0, 0, 0)
yellow = (255, 255, 0)

# Creating window
screen_width = 1040
screen_height = 500
gameWindow = pygame.display.set_mode((screen_width, screen_height))

# Background Image
bgimg = pygame.image.load("tack.jpg")
bgimg = pygame.transform.scale(bgimg, (screen_width, screen_height)).convert_alpha()
intro_img = pygame.image.load("home.jpg")
intro_img = pygame.transform.scale(intro_img, (screen_width, screen_height)).convert_alpha()
outer_img = pygame.image.load("lobby.jpg")
outer_img = pygame.transform.scale(outer_img, (screen_width, screen_height)).convert_alpha()

# Game Title
pygame.display.set_caption("Coin Reaction")
pygame.display.update()
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 55)


def text_screen(text, color, x, y):
    screen_text = font.render(text, True, color)
    gameWindow.blit(screen_text, [x, y])


def welcome():
    exit_game = False
    while not exit_game:
        gameWindow.fill((233, 210, 229))
        gameWindow.blit(intro_img, (0, 0))
        #text_screen("Welcome to the World of Racing", red, 180, 210)
        #text_screen("Press Space Bar To Play", red, 230, 250)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    pygame.mixer.music.load('Arcade_Racer_proud_music_128_preview.mp3')
                    pygame.mixer.music.play()
                    gameloop()

        pygame.display.update()
        clock.tick(60)


# Game Loop
def gameloop():
    # Game specific variables
    exit_game = False
    game_over = False
    catch_x = 50
    catch_y = 250

    velocity_x = 0
    velocity_y = 0
    food_vel_x = 0
    food_vel_y = 0

    # Check if hiscore file exists
    if (not os.path.exists("hiscore.txt")):
        with open("hiscore.txt", "w") as f:
            f.write("0")

    with open("hiscore.txt", "r") as f:  # used for reading hiscore.txt it contain our old highscore
        hiscore = f.read()

    food_x = random.randint(1000, 1020)  # this is used for generating coin in x axis in given range it will generate nu
    food_y = random.randint(120,350)  # this is used for generating coin in y axis in given range it will generate number
    score = 0 # score is set to be default zero
    init_velocity = 2 # car's initial velocit or speed
    food_init_velocity = 5  # food initial velocity or speed
    car_x = 60 # height of car
    car_y = 30 # width of car
    fps = 60

    while not exit_game:
        if game_over:
            with open("hiscore.txt", "w") as f:
                f.write(str(hiscore))
            gameWindow.blit(outer_img, (0, 0))
            text_screen("Press Enter To Continue", white, 100, 230)
            if score == int(hiscore):
                text_screen("amazing you just broke old highscore", white, 30, 20)
            text_screen("Score: " + str(score) + "  Highscore: " + str(hiscore), white, 150, 260)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        welcome()

        else:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True
                if event.type == pygame.KEYDOWN:
                    food_vel_x = -food_init_velocity
                    food_vel_y = 0

                    if event.key == pygame.K_RIGHT:
                        velocity_x = 3
                        velocity_y = 0

                    if event.key == pygame.K_LEFT:
                        velocity_x = -3
                        velocity_y = 0

                    if event.key == pygame.K_UP:
                        velocity_y = -init_velocity
                        velocity_x = 0

                    if event.key == pygame.K_DOWN:
                        velocity_y = init_velocity
                        velocity_x = 0

                    if event.key == pygame.K_q:
                        score += 10

            catch_x = catch_x + velocity_x
            catch_y = catch_y + velocity_y
            food_x = food_x + food_vel_x
            food_y = food_y + food_vel_y

            if abs(catch_x - food_x) < 50 and abs(catch_y - food_y) < 25:
                score += 10
                food_x = random.randint(1000, 1020)
                food_y = random.randint(130, 350)

            if score > 50:
                food_init_velocity = 6
                init_velocity = 3
            elif score > 100:
                food_init_velocity = 3
                init_velocity = init_velocity + 7
            elif score > 150:
                food_init_velocity = 3
                init_velocity = init_velocity + 8
            elif score > 200:
                food_init_velocity = 4
                init_velocity = init_velocity + 9
            elif score > 250:
                food_init_velocity = 4
                init_velocity = init_velocity + 10
            elif score > 300:
                food_init_velocity = 4
                init_velocity = init_velocity + 11

            gameWindow.fill(white)
            gameWindow.blit(bgimg, (0, 0))
            text_screen("Score: " + str(score) + "  Hiscore: " + str(hiscore), red, 5, 5)



            def game_obj(argument):
                if argument == 1:
                  pygame.draw.circle(gameWindow, yellow, [food_x, food_y], 15)

                if argument == 2:
                    pygame.draw.circle(gameWindow, black, [food_x, food_y], 15)

            argument = random.randint(1, 2)
            game_obj(argument)

            pygame.draw.rect(gameWindow, black, [catch_x, catch_y, car_x, car_y])


        if catch_y < 100 or catch_y > 350:
            game_over = True
            pygame.mixer.music.load('mixkit-funny-game-over-2878.wav')
            pygame.mixer.music.play()

        if food_x < 0 :
            game_over = True
            pygame.mixer.music.load('mixkit-funny-game-over-2878.wav')
            pygame.mixer.music.play()

        pygame.display.update()
        clock.tick(fps)

    pygame.quit()
    quit()


welcome()
