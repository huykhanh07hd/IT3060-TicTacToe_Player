SIZE = 5
WIN_LENGTH = 4

board = [' ' for _ in range(SIZE * SIZE)]
win_condition = []

for r in range(SIZE):
    for c in range(SIZE):
        # Ngang
        if c + WIN_LENGTH <= SIZE:
            win_condition.append(
                tuple(r * SIZE + c + k for k in range(WIN_LENGTH))
            )

        # Dọc
        if r + WIN_LENGTH <= SIZE:
            win_condition.append(
                tuple((r + k) * SIZE + c for k in range(WIN_LENGTH))
            )

        # Chéo xuống phải
        if r + WIN_LENGTH <= SIZE and c + WIN_LENGTH <= SIZE:
            win_condition.append(
                tuple((r + k) * SIZE + c + k for k in range(WIN_LENGTH))
            )

        # Chéo xuống trái
        if r + WIN_LENGTH <= SIZE and c - WIN_LENGTH + 1 >= 0:
            win_condition.append(
                tuple((r + k) * SIZE + c - k for k in range(WIN_LENGTH))
            )

def check_winner(board):
    for condition in win_condition:
        first = board[condition[0]]
        if first != ' ' and all(board[i] == first for i in condition):
            return first
    return 'Tie' if ' ' not in board else None

def print_board(b):
    print("\nBàn cờ hiện tại")
    for i in range(SIZE):
        print(f" {b[SIZE*i]} | {b[SIZE*i+1]} | {b[SIZE*i+2]} | {b[SIZE*i+3]} | {b[SIZE*i+4]} ")
        if i < SIZE - 1:
            print("---+---+---+---+---")
    print()
        
def print_guide():
    print("Sơ đồ vị trí các ô (từ 0 đến 24):")
    print(" 0 | 1 | 2 | 3 | 4 ")
    print("---+---+---+---+---")
    print(" 5 | 6 | 7 | 8 | 9 ")
    print("---+---+---+---+---")
    print("10 | 11 | 12 | 13 | 14 ")
    print("---+---+---+---+---")
    print("15 | 16 | 17 | 18 | 19 ")
    print("---+---+---+---+---")
    print("20 | 21 | 22 | 23 | 24 ")
    print()

