import pygame
import sys
from gui.interface import GameUI
from gui.button import Button 
from ai import CaroAI 

def main():
    ai = CaroAI(size=15)
    ui = GameUI(ai)
    
    center_x = 540 // 2
    center_y = 540 // 2
    
    # Các nút ở BƯỚC 1 (Chọn AI)
    button_Minimax = Button(ui.buttonSurf, center_x - 75, center_y + 20, "MINIMAX", 15)
    button_AlphaBeta = Button(ui.buttonSurf, center_x + 75, center_y + 20, "ALPHA-BETA", 14)

    # Các nút ở BƯỚC 2 (Chọn quân)
    button_X = Button(ui.buttonSurf, center_x - 75, center_y + 20, "Player X", 15)
    button_O = Button(ui.buttonSurf, center_x + 75, center_y + 20, "Player O", 15)
    
    # Biến kiểm soát trạng thái
    algo_chosen = False
    game_started = False
    game_over = False
    selected_algorithm = "alphabeta"
    
    # Vẽ màn hình chọn thuật toán đầu tiên
    ui.screen.blit(ui.board, (0, 0))
    ui.drawAlgoMenu() 
    
    running = True
    while running:
        # Xử lý hiệu ứng Hover cho các nút tùy theo trạng thái
        if not algo_chosen:
            button_Minimax.draw(ui.screen)
            button_AlphaBeta.draw(ui.screen)
        elif not game_started and not game_over:
            button_X.draw(ui.screen)
            button_O.draw(ui.screen)
        elif game_over:
            ui.button_Replay.draw(ui.screen)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = pygame.mouse.get_pos()
                
                # -----------------------------------------------------
                # 0. CHƠI LẠI (Reset Game về BƯỚC 1)
                # -----------------------------------------------------
                if game_over:
                    if ui.button_Replay.rect.collidepoint(pos):
                        ai.board = [[0 for _ in range(15)] for _ in range(15)]
                        ai.turn = 0
                        algo_chosen = False
                        game_started = False
                        game_over = False
                        
                        ui.screen.blit(ui.board, (0, 0))
                        ui.drawAlgoMenu()
                    continue 
                
                # -----------------------------------------------------
                # 1. BƯỚC 1: XỬ LÝ CHỌN THUẬT TOÁN
                # -----------------------------------------------------
                if not algo_chosen:
                    if button_Minimax.rect.collidepoint(pos):
                        selected_algorithm = "minimax"
                        algo_chosen = True
                        ui.screen.blit(ui.board, (0, 0))
                        ui.drawColorMenu()  # Chuyển sang vẽ bảng chọn X/O
                    elif button_AlphaBeta.rect.collidepoint(pos):
                        selected_algorithm = "alphabeta"
                        algo_chosen = True
                        ui.screen.blit(ui.board, (0, 0))
                        ui.drawColorMenu()  # Chuyển sang vẽ bảng chọn X/O
                    continue

                # -----------------------------------------------------
                # 2. BƯỚC 2: XỬ LÝ CHỌN MÀU BẮT ĐẦU TRẬN
                # -----------------------------------------------------
                if not game_started:
                    ui.checkColorChoice(button_X, button_O, pos)
                    if ai.turn != 0: 
                        game_started = True
                        ui.screen.blit(ui.board, (0, 0)) 
                        pygame.display.update()
                        
                        if ai.turn == 1: 
                            print(f"AI đi trước (Chế độ: {selected_algorithm})...")
                            # Truyền thuật toán đã chọn vào hàm get_best_move
                            best_move, _ = ai.get_best_move(depth=2, algorithm=selected_algorithm)
                            if best_move:
                                r, c = best_move
                                ai.make_move(r, c, 1)
                                ui.drawPiece(ui.colorState[1], r, c)
                                ai.turn = -1 
                        continue
                
                # -----------------------------------------------------
                # 3. BƯỚC 3: TRONG TRẬN ĐẤU
                # -----------------------------------------------------
                if game_started and not game_over and ai.turn == -1:
                    x, y = pos
                    MARGIN = 540 / 16
                    GRID = 540 / 16
                    
                    c = int((x - MARGIN) / GRID)
                    r = int((y - MARGIN) / GRID)
                    
                    c = max(0, min(14, c))
                    r = max(0, min(14, r))
                    
                    if ai.is_valid_move(r, c):
                        ai.make_move(r, c, -1)
                        ui.drawPiece(ui.colorState[-1], r, c)
                        
                        winner = ai.check_winner()
                        if winner is not None:
                            ui.drawResult(tie=(winner == 0)) 
                            game_over = True
                            continue 
                            
                        ai.turn = 1 
                        pygame.display.update() 
                        
                        print(f"AI đang suy nghĩ (Chế độ: {selected_algorithm})...")
                        # Truyền thuật toán đã chọn vào hàm get_best_move
                        best_move, _ = ai.get_best_move(depth=2, algorithm=selected_algorithm)
                        
                        if best_move:
                            ai_r, ai_c = best_move
                            ai.make_move(ai_r, ai_c, 1)
                            ui.drawPiece(ui.colorState[1], ai_r, ai_c)
                            
                            winner = ai.check_winner()
                            if winner is not None:
                                ui.drawResult(tie=(winner == 0)) 
                                game_over = True
                                continue
                                
                        ai.turn = -1 

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()