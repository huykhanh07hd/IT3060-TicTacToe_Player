import importlib

# Ánh xạ (độ khó, lượt đi đầu) -> tên file module tương ứng
GAME_MODULES = {
    ("1", "1"): "AI_first_minimax",
    ("1", "2"): "Human_first_minimax",
    ("2", "1"): "AI_first_minimax_ab_pruning",
    ("2", "2"): "Human_first_minimax_ab_pruning",  # Sẽ cập nhật sau
    ("3", "1"): "AI_first_MCTS",
    ("3", "2"): "Human_first_MCTS",                # Sẽ cập nhật sau
}


def choose_option(prompt, valid_options):
    while True:
        choice = input(prompt).strip()
        if choice in valid_options:
            return choice
        print(f"Lựa chọn không hợp lệ. Vui lòng nhập một trong các giá trị: {', '.join(valid_options)}")


def main():
    while True:
        print("\n=== TIC-TAC-TOE 5x5 (4-IN-A-ROW) ===")
        print("Chọn độ khó:")
        print("  1. Easy   (Minimax giới hạn độ sâu)")
        print("  2. Medium (Minimax Alpha-Beta Pruning)")
        print("  3. Hard   (Monte Carlo Tree Search - MCTS)")
        print("  0. Thoát")

        difficulty = choose_option("Nhập lựa chọn độ khó (0-3): ", {"0", "1", "2", "3"})
        if difficulty == "0":
            print("Tạm biệt!")
            break

        print("\nChọn bên đi trước:")
        print("  1. AI đi trước")
        print("  2. Người chơi đi trước")

        first_turn = choose_option("Nhập lựa chọn bên đi trước (1-2): ", {"1", "2"})

        module_name = GAME_MODULES[(difficulty, first_turn)]

        try:
            game_module = importlib.import_module(module_name)
            game_module.play_game()
        except ModuleNotFoundError:
            print(f"\n[Thông báo] Chế độ này ({module_name}.py) chưa được cập nhật. Vui lòng chọn chế độ khác!")
        except AttributeError:
            print(f"\n[Lỗi] File {module_name}.py chưa có hàm play_game().")

        again = input("\nBạn có muốn chơi lại không (y/n): ").strip().lower()
        if again != "y":
            print("Sayonara u r so chicken")
            break


if __name__ == "__main__":
    main()