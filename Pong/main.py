import pygame, sys
from settings import *
from player import *

class Game():
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_over = False
        self.restart = False
        self.boundaries = []
        
    
    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            
    def newGame(self):
        self.boundaries.clear()
        self.player1 = Player(SCREENWIDTH - 45, SCREENHEIGHT / 2, PLAYERBARWIDTH, PLAYERBARHEIGHT, 'Right')
        self.player2 = Player(45, SCREENHEIGHT / 2, PLAYERBARWIDTH, PLAYERBARHEIGHT, 'Left')
        self.ball = Ball()
    
    def gameover(self):
        gameover_text = FONT.render(f"Game Over, {self.winner_text}", True, WHITE)
        retry_text = FONT.render("Press R to Retry or Q to Quit", True, WHITE)
        self.screen.blit(gameover_text, (SCREENWIDTH // 2 - gameover_text.get_width() // 2, SCREENHEIGHT // 2 - gameover_text.get_height() // 2 - 100))
        self.screen.blit(retry_text, (SCREENWIDTH // 2 - retry_text.get_width() // 2, SCREENHEIGHT // 2 - retry_text.get_height() // 2 - 20))
        keys = pygame.key.get_pressed()
        if keys[pygame.K_r] and self.game_over:
            self.restart = True
        elif keys[pygame.K_q] and self.game_over:
            self.running = False
            self.restart = False
        pygame.display.update()
    
    def checkWin(self):
        if self.player1.score >= TARGET_SCORE:
            self.game_over = True
            self.winner_text = 'YOU WIN!'
        if self.player2.score >= TARGET_SCORE:
            self.game_over = True
            self.winner_text = 'YOU LOSE!'

    def draw_pong_map(self, screen, width, height):
        boundary_thickness = 10
        boundary_top = pygame.draw.rect(screen, WHITE, pygame.Rect(0, 0, width, boundary_thickness))  # Top boundary
        self.boundaries.append(boundary_top)
        boundary_bottom = pygame.draw.rect(screen, WHITE, pygame.Rect(0, height - boundary_thickness, width, boundary_thickness))  # Bottom boundary
        self.boundaries.append(boundary_bottom)
        boundary_left = pygame.draw.rect(screen, WHITE, pygame.Rect(0, 0, boundary_thickness, height))  # Left boundary
        self.boundaries.append(boundary_left)
        boundary_right = pygame.draw.rect(screen, WHITE, pygame.Rect(width - boundary_thickness, 0, boundary_thickness, height))  # Right boundary
        self.boundaries.append(boundary_right)

        # Draw the center line
        center_line_thickness = 5
        center_line_length = 20
        for y in range(0, height, center_line_length * 2):
            pygame.draw.rect(screen, WHITE, pygame.Rect(width // 2 - center_line_thickness // 2, y, center_line_thickness, center_line_length)) 

    def drawScore(self):
        player1_score_text = FONT.render(str(self.player1.score), True, WHITE)
        player2_score_text = FONT.render(str(self.player2.score), True, WHITE)
        self.screen.blit(player1_score_text, (SCREENWIDTH / 2 + 55, 50))
        self.screen.blit(player2_score_text,(SCREENWIDTH / 2 - 90, 50))
        
    def draw(self):
        self.screen.fill(BLACK)
        self.clock.tick(FPS)
        self.draw_pong_map(self.screen, SCREENWIDTH, SCREENHEIGHT)
        self.player1.drawPlayer(self.screen)
        self.player2.drawPlayer(self.screen)
        self.ball.drawBall(self.screen)
        self.drawScore()
        
        pygame.display.update()
        
    def run(self):
        while self.running:
            self.events()
            if not self.game_over:
                self.player1.move()
                self.player1.checkCollision(self.boundaries)
                self.player2.ai(self.ball.rect.y)
                self.player2.aiCollision(self.boundaries)
                self.ball.move()
                self.ball.ballCollision(self.boundaries, self.player1.rect, self.player2.rect, self.player1, self.player2)
                self.checkWin()
                self.draw()
            else:
                self.gameover()
                if self.restart:
                    self.newGame()
                    self.restart = False
                    self.game_over = False
                
            self.clock.tick(FPS)
        self.running = False
        pygame.quit()
        sys.exit()
if __name__ == '__main__' :
    game = Game()
    game.newGame()
    game.run()
    