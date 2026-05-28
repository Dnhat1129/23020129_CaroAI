import pygame
import os
from gui.button import *
import source.utils as utils

SIZE = 540 
PIECE = 32 
N = 15
MARGIN = SIZE / 16
GRID = SIZE / 16

FPS = 60 

class GameUI(object):
    def __init__(self, ai):
        self.ai = ai
        self.colorState = {} 
        self.mapping = utils.create_mapping()
        
        pygame.init()
        self.screen = pygame.display.set_mode((SIZE, SIZE))
        pygame.display.set_caption('Play CaroAI!')

        self.board = pygame.image.load(os.path.join("assets", 'board.png')).convert()
        self.board = pygame.transform.scale(self.board, (SIZE, SIZE))
        
        self.Xcaro = pygame.image.load(os.path.join("assets", 'X_caro.png')).convert_alpha()
        self.Ocaro = pygame.image.load(os.path.join("assets", 'O_caro.png')).convert_alpha()
        self.Xcaro = pygame.transform.scale(self.Xcaro, (PIECE, PIECE))
        self.Ocaro = pygame.transform.scale(self.Ocaro, (PIECE, PIECE))

        self.menuBoard = pygame.image.load(os.path.join("assets", "menu_board.png")).convert_alpha()
        self.buttonSurf = pygame.image.load(os.path.join("assets", "button.png")).convert_alpha()
        
        # Mở rộng nút bấm ra kích thước 130x60 để chứa vừa chữ ALPHA-BETA
        self.buttonSurf = pygame.transform.scale(self.buttonSurf, (130, 60)) 
        
        self.button_Replay = Button(self.buttonSurf, SIZE//2, 155, "PLAY AGAIN", 15)
        
        self.screen.blit(self.board, (0,0))
        pygame.display.update()

    def drawAlgoMenu(self): 
        menu_board = pygame.transform.scale(self.menuBoard, (350,120))
        menu_board_rect = menu_board.get_rect(center = self.screen.get_rect().center)

        menu_font = pygame.font.SysFont("arial", 20)
        menu_text = menu_font.render('CHOOSE AI MODE: ', True, 'white')
        text_rect = menu_text.get_rect(center=(350//2, 35))
        menu_board.blit(menu_text, text_rect)
        
        self.screen.blit(menu_board, menu_board_rect)
        pygame.display.update()

    def drawColorMenu(self): 
        menu_board = pygame.transform.scale(self.menuBoard, (350,120))
        menu_board_rect = menu_board.get_rect(center = self.screen.get_rect().center)

        menu_font = pygame.font.SysFont("arial", 20)
        menu_text = menu_font.render('CHOOSE X OR O: ', True, 'white')
        text_rect = menu_text.get_rect(center=(350//2, 35))
        menu_board.blit(menu_text, text_rect)
        
        self.screen.blit(menu_board, menu_board_rect)
        pygame.display.update()
        
    def checkColorChoice(self, button_X, button_O, pos):
        if button_X.rect.collidepoint(pos):
            self.colorState[-1] = 'Xcaro'  
            self.colorState[1] = 'Ocaro'   
            self.ai.turn = -1
        elif button_O.rect.collidepoint(pos):
            self.colorState[-1] = 'Ocaro'  
            self.colorState[1] = 'Xcaro'   
            self.ai.turn = 1

    def drawPiece(self, state, r, c):
        MARGIN = 540 / 16
        GRID = 540 / 16
        PIECE = 32
        
        center_x = MARGIN + c * GRID + (GRID / 2)
        center_y = MARGIN + r * GRID + (GRID / 2)
        
        draw_x = int(center_x - PIECE / 2)
        draw_y = int(center_y - PIECE / 2)

        if state == 'Xcaro':    
            self.screen.blit(self.Xcaro, (draw_x, draw_y))
        elif state == 'Ocaro':  
            self.screen.blit(self.Ocaro, (draw_x, draw_y))
        pygame.display.update()

    def drawResult(self, tie=False):
        menu_board = pygame.transform.scale(self.menuBoard, (400,190))
        width, height = menu_board.get_size()
        font = pygame.font.SysFont('arial', 25, True)
        
        if tie:
            text = "It's a TIE! "
            render_text = font.render(str.upper(text), True, 'white')
            text_size = render_text.get_size()
            (x, y) = (width//2 - text_size[0]//2, height//4 - text_size[1]//2)
            menu_board.blit(render_text, (x, y))
        else:
            text = 'The winner is: '
            render_text = font.render(str.upper(text), True, 'white')
            size1 = render_text.get_size()
            (x1, y1) = (width//2 - size1[0]//2, 30)

            win_code = self.ai.check_winner()
            if win_code == 1:
                winner_name = "AI"
            else:
                winner_name = "YOU"
                
            render_winner = font.render(winner_name, True, 'yellow') 
            size2 = render_winner.get_size()
            (x2, y2) = (width//2 - size2[0]//2, 30 + size1[1])

            menu_board.blit(render_text, (x1, y1))
            menu_board.blit(render_winner, (x2, y2))

        self.screen.blit(menu_board, (SIZE//2 - width//2, MARGIN//2))
        pygame.display.update()