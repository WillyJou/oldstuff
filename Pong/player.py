import pygame
from settings import *

class Player():
    def __init__(self, x, y, player_width, player_height, side):
        self.rect = pygame.Rect(x, y, player_width, player_height)
        self.score = 0
        self.side = side
        
    def move(self):
        self.pos = pygame.mouse.get_pos()
        self.rect.centery = self.pos[1]
        if self.pos[1] < 0:
            self.rect.centery = 0
        elif self.pos[1] > SCREENHEIGHT:
            self.rect.centery = SCREENHEIGHT
        else:
            self.rect.centery = self.pos[1]
            
    def checkCollision(self, obstacle_list):
        for obstacle in obstacle_list:
            if self.rect.colliderect(obstacle) and obstacle == obstacle_list[0]:
                self.rect.centery = PLAYERBARHEIGHT / 2
            if self.rect.colliderect(obstacle) and obstacle == obstacle_list[1]:
                self.rect.centery = SCREENHEIGHT - PLAYERBARHEIGHT / 2
                
    def ai(self, ball_recty):
        if self.rect.top < ball_recty:
            self.rect.top += AISPEED
        if self.rect.bottom > ball_recty:
            self.rect.bottom -= AISPEED
            
    def aiCollision(self, obstacle_list):
        for obstacle in obstacle_list:
            if self.rect.colliderect(obstacle) and obstacle == obstacle_list[0]:
                self.rect.centery = PLAYERBARHEIGHT / 2
                self.rect.centery += AISPEED
            if self.rect.colliderect(obstacle) and obstacle == obstacle_list[1]:
                self.rect.centery = SCREENHEIGHT - PLAYERBARHEIGHT / 2
                self.rect.centery -= AISPEED
        
    def drawPlayer(self, screen):
        pygame.draw.rect(screen, WHITE, self.rect)
        
class Ball():
    def __init__(self):
        self.rect = pygame.Rect(SCREENWIDTH / 2, SCREENHEIGHT / 2, 15, 15)
        self.x_speed = 1
        self.y_speed = 1
    
    def move(self):
        self.rect.x += self.x_speed * BALLSPEED
        self.rect.y += self.y_speed * BALLSPEED
    
    def ballCollision(self, boundary_list, player1_rect, player2_rect, player1, player2):
        for obstacle in boundary_list:
            if self.rect.colliderect(obstacle) and obstacle == boundary_list[0]: #collides with top boundary
                self.y_speed = 1
                ball_hit_sfx.play()
            if self.rect.colliderect(obstacle) and obstacle == boundary_list[1]: #collides with bottom boundary
                self.y_speed = -1
                ball_hit_sfx.play()
            if self.rect.colliderect(obstacle) and obstacle == boundary_list[2]: #collides with left boundary
                self.rect.center = (SCREENWIDTH / 2, SCREENHEIGHT /2)
                player2_rect.centery = SCREENHEIGHT /2
                player1.score += 1
                score_sfx.play()
            if self.rect.colliderect(obstacle) and obstacle == boundary_list[3]: #collides with right boundary
                self.rect.center = (SCREENWIDTH / 2, SCREENHEIGHT /2)
                player2_rect.centery = SCREENHEIGHT /2
                player2.score += 1
                score_sfx.play()
        if self.rect.colliderect(player1_rect):
            self.x_speed = -1
            ball_hit_player_sfx.play()
        if self.rect.colliderect(player2_rect):
            self.x_speed = 1
            ball_hit_player_sfx.play()
    
    def drawBall(self, screen):
        pygame.draw.rect(screen, WHITE, self.rect)
    