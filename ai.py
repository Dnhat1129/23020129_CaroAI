# ai.py
import time

class CaroAI:
    def __init__(self, size=15):
        self.size = size
        self.board = [[0 for _ in range(size)] for _ in range(size)]
        self.turn = 0 
        self.nodes_visited = 0
        self.evaluation_time = 0

    def is_valid_move(self, row, col):
        return 0 <= row < self.size and 0 <= col < self.size and self.board[row][col] == 0

    def make_move(self, row, col, player):
        if self.is_valid_move(row, col):
            self.board[row][col] = player
            return True
        return False

    def undo_move(self, row, col):
        self.board[row][col] = 0

    def check_winner(self):
        directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
        empty_cells = 0
        
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c] == 0:
                    empty_cells += 1
                    continue
                
                player = self.board[r][c]
                for dr, dc in directions:
                    count = 0
                    for step in range(4): 
                        nr, nc = r + step * dr, c + step * dc
                        if 0 <= nr < self.size and 0 <= nc < self.size and self.board[nr][nc] == player:
                            count += 1
                        else:
                            break
                    
                    if count == 4: 
                        return player
                        
        if empty_cells == 0:
            return 0 
            
        return None 

    def evaluate_window(self, window, ai_player, human_player):
        score = 0
        ai_count = window.count(ai_player)
        human_count = window.count(human_player)
        empty_count = window.count(0)

        if ai_count == 4:
            score += 100000
        elif human_count == 4:
            score -= 100000
        elif ai_count == 3 and empty_count == 1:
            score += 1000  
        elif human_count == 3 and empty_count == 1:
            score -= 5000  
        elif ai_count == 2 and empty_count == 2:
            score += 100   
        elif human_count == 2 and empty_count == 2:
            score -= 100   

        return score

    def evaluate_board(self, ai_player, human_player):
        total_score = 0
        
        for r in range(self.size):
            for c in range(self.size - 3):
                window = [self.board[r][c+i] for i in range(4)]
                total_score += self.evaluate_window(window, ai_player, human_player)

        for c in range(self.size):
            for r in range(self.size - 3):
                window = [self.board[r+i][c] for i in range(4)]
                total_score += self.evaluate_window(window, ai_player, human_player)

        for r in range(self.size - 3):
            for c in range(self.size - 3):
                window = [self.board[r+i][c+i] for i in range(4)]
                total_score += self.evaluate_window(window, ai_player, human_player)

        for r in range(3, self.size):
            for c in range(self.size - 3):
                window = [self.board[r-i][c+i] for i in range(4)]
                total_score += self.evaluate_window(window, ai_player, human_player)

        return total_score

    def has_adjacent_piece(self, r, c):
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.size and 0 <= nc < self.size:
                    if self.board[nr][nc] != 0:
                        return True
        return False

    def get_available_moves(self):
        moves = []
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c] == 0 and self.has_adjacent_piece(r, c):
                    moves.append((r, c))
        
        if not moves:
            return [(self.size // 2, self.size // 2)]
        return moves

    def sort_moves(self, moves, player):
        """
        Sắp xếp nước đi (Move Ordering).
        Đánh giá sơ bộ các ô tiềm năng, ưu tiên xét các ô tạo được chuỗi dài trước.
        Việc đưa nhánh tốt lên đầu giúp Alpha-Beta cắt tỉa (pruning) được tối đa.
        """
        move_scores = []
        for r, c in moves:
            # Đi thử
            self.board[r][c] = player
            
            # Đánh giá sơ bộ bằng hàm evaluate_board hiện có ở độ sâu 1
            # Lượt của Máy thì tìm điểm dương cao nhất, Người thì tìm điểm âm sâu nhất
            score = self.evaluate_board(1, -1) if player == 1 else -self.evaluate_board(1, -1)
            
            # Rút lại nước đi
            self.board[r][c] = 0
            
            move_scores.append((score, (r, c)))

        # Sắp xếp danh sách dựa trên điểm số (từ cao xuống thấp)
        move_scores.sort(key=lambda x: x[0], reverse=True)
        
        # Trả về danh sách chỉ chứa tọa độ đã được sắp xếp
        return [move[1] for move in move_scores]

    def pure_minimax(self, depth, is_maximizing):
        """THUẬT TOÁN 1: Minimax gốc (Không cắt tỉa - Phải duyệt toàn bộ)"""
        self.nodes_visited += 1
        
        winner = self.check_winner()
        if winner == 1: return 1000000
        elif winner == -1: return -1000000
        elif winner == 0: return 0
            
        if depth == 0:
            return self.evaluate_board(1, -1) 
            
        moves = self.get_available_moves()
        
        if is_maximizing:
            max_eval = float('-inf')
            for r, c in moves:
                self.make_move(r, c, 1)
                eval = self.pure_minimax(depth - 1, False)
                self.undo_move(r, c)
                max_eval = max(max_eval, eval)
            return max_eval
        else:
            min_eval = float('inf')
            for r, c in moves:
                self.make_move(r, c, -1)
                eval = self.pure_minimax(depth - 1, True)
                self.undo_move(r, c)
                min_eval = min(min_eval, eval)
            return min_eval

    def alphabeta(self, depth, is_maximizing, alpha=float('-inf'), beta=float('inf')):
        """THUẬT TOÁN 2: Minimax có cắt tỉa Alpha-Beta Pruning"""
        self.nodes_visited += 1
        
        winner = self.check_winner()
        if winner == 1: return 1000000
        elif winner == -1: return -1000000
        elif winner == 0: return 0
            
        if depth == 0:
            return self.evaluate_board(1, -1) 
            
        moves = self.get_available_moves()
        
        if is_maximizing:
            max_eval = float('-inf')
            for r, c in moves:
                self.make_move(r, c, 1)
                eval = self.alphabeta(depth - 1, False, alpha, beta)
                self.undo_move(r, c)
                
                max_eval = max(max_eval, eval)
                alpha = max(alpha, eval)
                # ĐIỀU KIỆN CẮT TỈA
                if beta <= alpha:
                    break 
            return max_eval
            
        else:
            min_eval = float('inf')
            for r, c in moves:
                self.make_move(r, c, -1)
                eval = self.alphabeta(depth - 1, True, alpha, beta)
                self.undo_move(r, c)
                
                min_eval = min(min_eval, eval)
                beta = min(beta, eval)
                # ĐIỀU KIỆN CẮT TỈA
                if beta <= alpha:
                    break 
            return min_eval

    def get_best_move(self, depth=2, algorithm="alphabeta"):
        """
        Hàm chính: Có thể chọn thuật toán ('minimax' hoặc 'alphabeta')
        """
        start_time = time.time()
        self.nodes_visited = 0
        best_val = float('-inf')
        
        moves = self.get_available_moves()
        
        # Áp dụng Move Ordering nếu dùng Alpha-Beta để tối ưu hóa
        if algorithm == "alphabeta":
            moves = self.sort_moves(moves, 1)
            
        best_move = moves[0] if moves else None
        
        for r, c in moves:
            self.make_move(r, c, 1) 
            
            # Chọn thuật toán để gọi
            if algorithm == "alphabeta":
                move_val = self.alphabeta(depth - 1, False, float('-inf'), float('inf'))
            else:
                move_val = self.pure_minimax(depth - 1, False)
                
            self.undo_move(r, c) 
            
            if move_val > best_val:
                best_val = move_val
                best_move = (r, c)
                
        self.evaluation_time = time.time() - start_time
        
        # LOG
        algo_name = "Alpha-Beta Pruning" if algorithm == "alphabeta" else "Pure Minimax"
        print("=" * 45)
        print(f"[Level 2] Chế độ AI: {algo_name}")
        print(f"-> Nước đi được chọn: {best_move}")
        print(f"-> Giá trị đánh giá: {best_val}")
        print(f"-> Số trạng thái đã xét: {self.nodes_visited} node(s)")
        print(f"-> Thời gian chạy: {self.evaluation_time:.5f} giây")
        print("=" * 45)
        
        return best_move, best_val