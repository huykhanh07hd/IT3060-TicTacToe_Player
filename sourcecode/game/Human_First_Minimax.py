import random

BOARD_SIZE = 5
WIN_LEN = 4
AI = 'O'
HUMAN = 'X'
EMPTY = '.'

# Tạo sẵn danh sách 28 cửa sổ gồm 4 ô liên tiếp (ngang, dọc, chéo) trên bàn 5x5
WINDOWS = []
# Ngang (10 cửa sổ)
for r in range(BOARD_SIZE):
    for c in range(BOARD_SIZE - WIN_LEN + 1):
        WINDOWS.append([(r, c + i) for i in range(WIN_LEN)])
# Dọc (10 cửa sổ)
for r in range(BOARD_SIZE - WIN_LEN + 1):
    for c in range(BOARD_SIZE):
        WINDOWS.append([(r + i, c) for i in range(WIN_LEN)])
# Chéo chính \ (4 cửa sổ)
for r in range(BOARD_SIZE - WIN_LEN + 1):
    for c in range(BOARD_SIZE - WIN_LEN + 1):
        WINDOWS.append([(r + i, c + i) for i in range(WIN_LEN)])
# Chéo phụ / (4 cửa sổ)
for r in range(BOARD_SIZE - WIN_LEN + 1):
    for c in range(WIN_LEN - 1, BOARD_SIZE):
        WINDOWS.append([(r + i, c - i) for i in range(WIN_LEN)])


def create_board():
    return [[EMPTY for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]


def print_board(board):
    print("\n   " + " ".join(str(c) for c in range(BOARD_SIZE)))
    for r in range(BOARD_SIZE):
        print(f"{r}  " + " ".join(board[r]))
    print()


def get_empty_cells(board):
    return [(r, c) for r in range(BOARD_SIZE) for c in range(BOARD_SIZE) if board[r][c] == EMPTY]


def check_winner(board):
    for window in WINDOWS:
        values = [board[r][c] for r, c in window]
        if values.count(AI) == WIN_LEN:
            return AI
        if values.count(HUMAN) == WIN_LEN:
            return HUMAN
    return None


def evaluate(board):
    """Chấm điểm bàn cờ theo góc nhìn của máy. Bên thắng được xét trước."""
    winner = check_winner(board)
    if winner == AI:
        return 10000
    if winner == HUMAN:
        return -10000

    score = 0
    for window in WINDOWS:
        values = [board[r][c] for r, c in window]
        ai_count = values.count(AI)
        human_count = values.count(HUMAN)

        # Chỉ cộng/trừ điểm cho các đường mở (không bị quân đối thủ chặn)
        if ai_count > 0 and human_count == 0:
            score += 10 ** ai_count
        elif human_count > 0 and ai_count == 0:
            score -= 10 ** human_count
    return score


def minimax(board, depth, is_maximizing):
    """Xét tối đa depth nước tiếp theo. Máy tối đa hóa điểm, người chơi tối thiểu hóa điểm."""
    winner = check_winner(board)
    if winner is not None or depth == 0 or not get_empty_cells(board):
        return evaluate(board)

    if is_maximizing:
        best_val = float('-inf')
        for r, c in get_empty_cells(board):
            board[r][c] = AI
            val = minimax(board, depth - 1, False)
            board[r][c] = EMPTY
            best_val = max(best_val, val)
        return best_val
    else:
        best_val = float('inf')
        for r, c in get_empty_cells(board):
            board[r][c] = HUMAN
            val = minimax(board, depth - 1, True)
            board[r][c] = EMPTY
            best_val = min(best_val, val)
        return best_val


def get_easy_move(board):
    """Mỗi lượt máy có 50% xác suất chọn ô trống ngẫu nhiên và 50% dùng Minimax."""
    empty_cells = get_empty_cells(board)

    if random.random() < 0.5:
        return random.choice(empty_cells)

    best_score = float('-inf')
    best_moves = []

    for r, c in empty_cells:
        board[r][c] = AI
        # Máy đã đi thử một nước. Minimax xét thêm tối đa một nước đáp trả của người chơi.
        score = minimax(board, depth=1, is_maximizing=False)
        board[r][c] = EMPTY

        if score > best_score:
            best_score = score
            best_moves = [(r, c)]
        elif score == best_score:
            best_moves.append((r, c))

    # Nếu nhiều nước cùng đạt điểm cao nhất, chọn ngẫu nhiên trong số đó.
    return random.choice(best_moves)


def play_game():
    board = create_board()
    current_turn = HUMAN

    print("=== TIC-TAC-TOE 5x5 (4-IN-A-ROW) - MỨC EASY ===")
    print("Bạn là 'O' (đi trước) | AI là 'X' (đi sau)")
    print_board(board)

    while True:
        if current_turn == AI:
            r, c = get_easy_move(board)
            board[r][c] = AI
            print(f"AI đánh vào ô: ({r}, {c})")
        else:
            while True:
                try:
                    raw = input("Lượt bạn (nhập hàng cột, VD: 2 3): ").strip().split()
                    r, c = int(raw[0]), int(raw[1])
                    if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and board[r][c] == EMPTY:
                        board[r][c] = HUMAN
                        break
                    print("Ô không hợp lệ hoặc đã có quân. Thử lại!")
                except (ValueError, IndexError):
                    print("Vui lòng nhập 2 số nguyên cách nhau bởi dấu cách (từ 0 đến 4).")

        print_board(board)

        winner = check_winner(board)
        if winner:
            print("AI thắng!" if winner == AI else "Bạn thắng!")
            break
        if not get_empty_cells(board):
            print("Hòa!")
            break

        current_turn = HUMAN if current_turn == AI else AI


if __name__ == "__main__":
    play_game()