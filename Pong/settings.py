import pygame
pygame.init()
# Display Settings
SCREENWIDTH = 1280
SCREENHEIGHT = 720
FPS = 144

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

#other

PLAYERBARHEIGHT = 90
PLAYERBARWIDTH = 15

BALLSPEED = 10
AISPEED = 20

TARGET_SCORE = 10

FONT = pygame.font.SysFont("Consolas", int(SCREENWIDTH / 20))

ball_hit_sfx = pygame.mixer.Sound('sounds/ballhit.mp3')
ball_hit_player_sfx = pygame.mixer.Sound('sounds/ballhitplayer.mp3')
score_sfx = pygame.mixer.Sound('sounds/beep.wav')