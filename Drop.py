import sys
import pygame
import random

pygame.init()

width = 800
height = 800
size = (width, height)
black =  (0,0,0)
screen = pygame.display.set_mode(size)
pygame.display.set_caption("Chicken Click Game")

image = pygame.image.load("chicken.png")
sizeI = (178,145)

chicken = pygame.transform.scale(image, sizeI)

#Load powerup image
powerup_image = pygame.image.load("idk1.png")
powerup_size = (120, 100)
powerup = pygame.transform.scale(powerup_image, powerup_size)

#Load background image
bg_image = pygame.image.load("bg.png")
background = pygame.transform.scale(bg_image, (width, height))

iterator = 0
numofchickens = 5
startX = []
startY = []
speed = []

#Powerup variables
powerup_x = random.randint(0, width - powerup.get_width())
powerup_y = 0 - random.randint(powerup.get_height(), powerup.get_height() * 2)
powerup_speed = 4.0
powerup_active = True
slowdown_time = 0
slowdown_duration = 5000  # 5 seconds in milliseconds
slowdown_factor = 0.3  # Chickens move at 30% speed
last_powerup_score = 0  # Track score when powerup was last activated
chicken_base_speed = 3.0  # Base speed for chickens
last_speed_increase_score = 0  # Track score when speed was last increased

while iterator < numofchickens:
  startX.append(random.randint(0, width - chicken.get_width() + 1))
  startY.append(0 - random.randint(chicken.get_height(), chicken.get_height() * 2))
  speed.append(chicken_base_speed)
  iterator += 1

replayscreen = False
score = 0
#Set up game over stuff
bigfont = pygame.font.SysFont(None, 200)
playagaintext = bigfont.render("Play Again?", True, (0,200,0))
pax = width/2 - playagaintext.get_rect().width/2

smallfont = pygame.font.SysFont(None, 100)
yestext = smallfont.render("YES", True, (0, 200, 0))
yesx = width/4 - yestext.get_rect().width/2
notext = smallfont.render("NO", True, (0,200,0))
nox = width - width/4 - yestext.get_rect().width/2

#Score font
scoreont = pygame.font.SysFont(None, 50)

#Clock for timing slowdown
clock = pygame.time.Clock()

#Game Loop

gameover = False

while gameover == False:
  dt = clock.tick(60)  # 60 FPS, returns milliseconds since last tick
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      gameover = True
    
    #Clicking on the Chickens
    if event.type == pygame.MOUSEBUTTONDOWN:
      coords = pygame.mouse.get_pos()
      if replayscreen == False:
        #Check powerup click
        if powerup_active and coords[0] >= powerup_x and coords[0] <= powerup_x + powerup.get_width() and coords[1] > powerup_y and coords[1] < powerup_y + powerup.get_height():
          slowdown_time = pygame.time.get_ticks() + slowdown_duration
          powerup_active = False
        else:
          iterator = 0
          while iterator < numofchickens:
            if coords[0] >= startX[iterator] and coords[0] <= startX[iterator] + chicken.get_width() and coords[1] > startY[iterator] and coords[1] < startY[iterator] + chicken.get_height():
              startX[iterator] =  random.randint(0, width - chicken.get_width() + 1)
              startY[iterator] = 0 - random.randint(chicken.get_height(), chicken.get_height() * 2)
              speed[iterator] = chicken_base_speed
              score += 1
              #Increase chicken speed every 10 clicks
              if score - last_speed_increase_score >= 10:
                chicken_base_speed += 0.5
                last_speed_increase_score = score
              #Spawn new powerup every 20 chickens clicked
              if score - last_powerup_score >= 20:
                powerup_x = random.randint(0, width - powerup.get_width())
                powerup_y = 0 - random.randint(powerup.get_height(), powerup.get_height() * 2)
                powerup_active = True
                last_powerup_score = score
              break
            iterator += 1
      else:
        if coords[0] > yesx and coords[0] < yesx + yestext.get_rect().width and coords[1] > 450 and coords[1] < 450 + yestext.get_rect().height:
          iterator = 0
          while iterator < numofchickens:
            startX[iterator] =  random.randint(0, width - chicken.get_width() + 1)
            startY[iterator] = 0 - random.randint(chicken.get_height(), chicken.get_height() * 2)
            speed[iterator] = chicken_base_speed
            iterator +=1
          score = 0
          powerup_x = random.randint(0, width - powerup.get_width())
          powerup_y = 0 - random.randint(powerup.get_height(), powerup.get_height() * 2)
          powerup_active = True
          slowdown_time = 0
          last_powerup_score = 0
          chicken_base_speed = 3.0
          last_speed_increase_score = 0
          replayscreen = False

        if coords[0] > nox and coords[0] < nox + notext.get_rect().width and coords[1] > 450 and coords[1] < 450 + notext.get_rect().height:
          gameover = True


  #Updating
  if replayscreen == False:
    #Determine current speed based on slowdown status
    current_time = pygame.time.get_ticks()
    if current_time < slowdown_time:
      current_speed_factor = slowdown_factor
    else:
      current_speed_factor = 1.0
    
    iterator = 0
    #Game over
    while iterator < numofchickens:
      if startY[iterator] + chicken.get_height() > height:
        replayscreen = True
        break
      startY[iterator] += speed[iterator] * current_speed_factor
      iterator += 1
    
    #Update powerup
    if powerup_active:
      if powerup_y + powerup.get_height() > height:
        powerup_x = random.randint(0, width - powerup.get_width())
        powerup_y = 0 - random.randint(powerup.get_height(), powerup.get_height() * 2)
      powerup_y += powerup_speed


  #Drawing

  if replayscreen == False:
    screen.blit(background, (0, 0))
    iterator = 0
    while iterator < numofchickens:
      screen.blit(chicken, (startX[iterator], startY[iterator]))
      iterator += 1

    #Draw powerup if active
    if powerup_active:
      screen.blit(powerup, (powerup_x, powerup_y))

    scoretext = scoreont.render("Score: " + str(score), True, (0, 200, 0))
    screen.blit(scoretext, (10, 10))
    
    #Display slowdown status
    current_time = pygame.time.get_ticks()
    if current_time < slowdown_time:
      time_remaining = (slowdown_time - current_time + 999) // 1000
      slowtext = scoreont.render(f"Slowed: {time_remaining}s", True, (0, 100, 200))
      screen.blit(slowtext, (10, 60))
    
    iterator = 0
  else:
    screen.fill((200,0,0))

    screen.blit(playagaintext, (pax, 150))
    screen.blit(yestext, (yesx, 450))
    screen.blit(notext, (nox, 450))

    scoretext = scoreont.render("Score: " + str(score), True, (255, 255, 255))
    scorex = width/2 - scoretext.get_rect().width/2
    screen.blit(scoretext, (scorex, 520))

  pygame.display.flip()

pygame.display.quit()