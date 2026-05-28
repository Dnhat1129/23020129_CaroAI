import random
import uuid

##### For managing the interface #####
SIZE = 540 #size of the board image
PIECE = 32 #size of the single pieces
N = 15
MARGIN = SIZE / 16
GRID = SIZE / 16

# Transform pygame pixel to boardMap coordinates
def pos_pixel2map(x, y):
    # Tính toán trực tiếp bằng toán học (nhanh và chính xác tuyệt đối với số thập phân)
    j = int(round((x - MARGIN) / GRID))
    i = int(round((y - MARGIN) / GRID))
    
    # Giới hạn giá trị để click chuột không bị văng ra khỏi mảng (từ 0 đến 14)
    j = max(0, min(N - 1, j))
    i = max(0, min(N - 1, i))
    
    return (i, j)

# Transform boardMap to pygame pixel coordinates
def pos_map2pixel(i, j):
    return (MARGIN + j * GRID - PIECE/2, MARGIN + i * GRID - PIECE/2)

def create_mapping():
    pos_mapping = {}
    for i in range(N):
        for j in range(N):
            # Tính thẳng tọa độ x, y bằng phép nhân
            x_pos = MARGIN + j * GRID
            y_pos = MARGIN + i * GRID
            pos_mapping[(i, j)] = (x_pos, y_pos)
            
    return pos_mapping

#### Pattern scores ####
def create_pattern_dict():
    x = -1
    patternDict = {}
    while (x < 2):
        y = -x
        # long_5
        patternDict[(x, x, x, x, x)] = 1000000 * x
        # live_4
        patternDict[(0, x, x, x, x, 0)] = 100000 * x
        patternDict[(0, x, x, x, 0, x, 0)] = 100000 * x
        patternDict[(0, x, 0, x, x, x, 0)] = 100000 * x
        patternDict[(0, x, x, 0, x, x, 0)] = 100000 * x
        # go_4
        patternDict[(0, x, x, x, x, y)] = 10000 * x
        patternDict[(y, x, x, x, x, 0)] = 10000 * x
        # dead_4
        patternDict[(y, x, x, x, x, y)] = -10 * x
        # live_3
        patternDict[(0, x, x, x, 0)] = 1000 * x
        patternDict[(0, x, 0, x, x, 0)] = 1000 * x
        patternDict[(0, x, x, 0, x, 0)] = 1000 * x
        # sleep_3
        patternDict[(0, 0, x, x, x, y)] = 100 * x
        patternDict[(y, x, x, x, 0, 0)] = 100 * x
        patternDict[(0, x, 0, x, x, y)] = 100 * x
        patternDict[(y, x, x, 0, x, 0)] = 100 * x
        patternDict[(0, x, x, 0, x, y)] = 100 * x
        patternDict[(y, x, 0, x, x, 0)] = 100 * x
        patternDict[(x, 0, 0, x, x)] = 100 * x
        patternDict[(x, x, 0, 0, x)] = 100 * x
        patternDict[(x, 0, x, 0, x)] = 100 * x
        patternDict[(y, 0, x, x, x, 0, y)] = 100 * x
        # dead_3
        patternDict[(y, x, x, x, y)] = -10 * x
        # live_2
        patternDict[(0, 0, x, x, 0)] = 100 * x
        patternDict[(0, x, x, 0, 0)] = 100 * x
        patternDict[(0, x, 0, x, 0)] = 100 * x
        patternDict[(0, x, 0, 0, x, 0)] = 100 * x
        # sleep_2
        patternDict[(0, 0, 0, x, x, y)] = 10 * x
        patternDict[(y, x, x, 0, 0, 0)] = 10 * x
        patternDict[(0, 0, x, 0, x, y)] = 10 * x
        patternDict[(y, x, 0, x, 0, 0)] = 10 * x
        patternDict[(0, x, 0, 0, x, y)] = 10 * x
        patternDict[(y, x, 0, 0, x, 0)] = 10 * x
        patternDict[(x, 0, 0, 0, x)] = 10 * x
        patternDict[(y, 0, x, 0, x, 0, y)] = 10 * x
        patternDict[(y, 0, x, x, 0, 0, y)] = 10 * x
        patternDict[(y, 0, 0, x, x, 0, y)] = 10 * x
        # dead_2
        patternDict[(y, x, x, y)] = -10 * x
        x += 2
    return patternDict

##### Zobrist Hashing #####
def init_zobrist():
    zTable = [[[uuid.uuid4().int  for _ in range(2)] \
                        for j in range(15)] for i in range(15)] #changed to 32 from 64
    return zTable

def update_TTable(table, hash, score, depth):
    table[hash] = [score, depth]