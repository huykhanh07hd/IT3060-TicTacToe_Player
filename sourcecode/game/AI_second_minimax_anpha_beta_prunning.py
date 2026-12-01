import random

SIZE = 5 // bảng kích thước 5x5
WIN_LEN = 4 // độ dài dây để chiến thắng

def create_board():
    return [' ' for _ in range(SIZE * SIZE)]

def print_board(b):
    print("\nBàn cờ hiện tại (5x5):")
    for r in range(SIZE):
        row_str = " | ".join(b[r * SIZE + c] for c in range(SIZE))
        print(f" {row_str} ")
        if r < SIZE - 1:
            print("---+" * (SIZE - 1) + "---")
    print()

def print_guide():
    print("Sơ đồ vị trí các ô (từ 0 đến 24):")
    for r in range(SIZE):
        row_str = " | ".join(f"{r * SIZE + c:2d}" for c in range(SIZE))
        print(f" {row_str} ")
        if r < SIZE - 1:
            print("----+-" * (SIZE - 1) + "----")
    print()

def get_all_windows():
    """Lấy tất cả các đoạn 4 ô liên tiếp (ngang, dọc, 2 đường chéo) trên bàn 5x5."""
    windows = []

    # Hàng ngang dây 4 để chiến thắng
    for r in range(SIZE):
        for c in range(SIZE - WIN_LEN + 1):
            windows.append([r * SIZE + (c + k) for k in range(WIN_LEN)])

    # Cột dọc dây 4 để chiến thắng
    for c in range(SIZE):
        for r in range(SIZE - WIN_LEN + 1):
            windows.append([(r + k) * SIZE + c for k in range(WIN_LEN)])

    # Đường chéo chính (xuống phải)
    windows.append([0, 6, 12, 18]);
    windows.append([6, 12, 18, 24]);
    windows.append([1, 7, 13, 19]);
    windows.append([5, 11, 17, 23]);

    # Đường chéo phụ (xuống trái)
    windows.append([4, 8, 12, 16]);
    windows.append([8, 12, 16, 20]);
    windows.append([3, 7, 11, 15]);
    windows.append([9, 13, 17, 21]);

    return windows

WINDOWS = get_all_windows()

def check_winner(b):
    for win in WINDOWS:
        vals = [b[idx] for idx in win]
        if vals[0] != ' ' and all(v == vals[0] for v in vals):
            return vals[0]  # 'X' hoặc 'O'
    if ' ' not in b:
        return 'Tie'
    return None

def evaluate_window(vals):
    """Chấm điểm 1 cửa sổ 4 ô cho 'X' (dương) và 'O' (âm)."""
    x_count = vals.count('X')
    o_count = vals.count('O')

    # Nếu đoạn 4 ô có cả X và O thì không ai có thể tạo dây 4 ở đoạn này
    if x_count > 0 and o_count > 0:
        return 0

    if x_count == 4:
        return 10000
    if o_count == 4:
        return -10000

    if x_count == 3 and o_count == 0:
        return 50
    if x_count == 2 and o_count == 0:
        return 10
    if x_count == 1 and o_count == 0:
        return 2

    if o_count == 3 and x_count == 0:
        return -50
    if o_count == 2 and x_count == 0:
        return -10
    if o_count == 1 and x_count == 0:
        return -2

    return 0

def evaluate_board(b):
    """Tổng điểm toàn bàn cờ: X muốn điểm cao (+), O muốn điểm thấp (-)."""
    score = 0
    for win in WINDOWS:
        # win là lấy từng mảng chứa các ô trong dây 4
        # cộng tất cả các giá trị của các dây độ dài 4
        score += evaluate_window([b[idx] for idx in win])
    return score

def minimax(b, depth, is_maximizing, alpha, beta):
    result = check_winner(b)
    if result == 'X':
        return 100000 + depth   # Thắng sớm càng được điểm cao
    if result == 'O':
        return -100000 - depth  # Thua muộn đỡ mất điểm hơn
    if result == 'Tie':
        return 0

    # Chạm giới hạn độ sâu -> dùng hàm lượng giá đánh giá thế cờ hiện tại
    if depth == 0:
        return evaluate_board(b)

    if is_maximizing:
        best_score = -float('inf')
        for i in range(SIZE * SIZE):
            if b[i] == ' ':
                b[i] = 'X'
                score = minimax(b, depth - 1, False, alpha, beta)
                b[i] = ' '
                best_score = max(best_score, score)
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break
        return best_score
    else:
        best_score = float('inf')
        for i in range(SIZE * SIZE):
            if b[i] == ' ':
                b[i] = 'O'
                score = minimax(b, depth - 1, True, alpha, beta)
                b[i] = ' '
                best_score = min(best_score, score)
                beta = min(beta, best_score)
                if beta <= alpha:
                    break
        return best_score

def ai_move(b, max_depth=3, random_rate=0.25):
    empty_cells = [i for i in range(SIZE * SIZE) if b[i] == ' ']
    if not empty_cells:
        return -1

    # 25% (nằm trong 20-30%) đi ngẫu nhiên
    if random.random() < random_rate:
        return random.choice(empty_cells)

    # 75% (nằm trong 70-80%) dùng Minimax Alpha-Beta với độ sâu 3
    best_score = float('inf')
    best_move = empty_cells[0]

    for i in empty_cells:
        b[i] = 'O'
        score = minimax(b, max_depth - 1, True, -float('inf'), float('inf'))
        b[i] = ' '
        if score < best_score:
            best_score = score
            best_move = i

    return best_move

def play_game():
    board = create_board()
    print("--- CHÀO MỪNG ĐẾN VỚI CARO 5x5 (4 LIÊN TIẾP THẮNG) ---")
    print("Bạn là [X], AI là [O] (Medium: ~25% Random, ~75% Minimax Alpha-Beta, depth=3).")
    print("Bạn đi trước.")
    print_guide()

    while True:
        while True:
            try:
                move = int(input("Lượt bạn đi! Vui lòng chọn một số nguyên từ 0 đến 24: "))
                if 0 <= move < SIZE * SIZE and board[move] == ' ':
                    board[move] = 'X'
                    break
                else:
                    print("Ô không hợp lệ hoặc đã có người đánh, hãy chọn ô trống từ 0 đến 24!")
            except ValueError:
                print("Vui lòng nhập một số nguyên từ 0 đến 24!")

        print_board(board)

        winner = check_winner(board)
        if winner is not None:
            if winner == 'Tie':
                print("Trận đấu hòa!")
            else:
                print(f"Chúc mừng người chơi ({winner}) đã chiến thắng!")
            break

        print("AI (O) đang suy nghĩ...")
        ai_choice = ai_move(board, max_depth=3, random_rate=0.25)
        board[ai_choice] = 'O'
        print(f"AI đã đánh vào ô số {ai_choice}")
        print_board(board)

        winner = check_winner(board)
        if winner is not None:
            if winner == 'Tie':
                print("Trận đấu hòa!")
            else:
                print(f"Chúc mừng AI ({winner}) đã chiến thắng!")
            break

play_game()
