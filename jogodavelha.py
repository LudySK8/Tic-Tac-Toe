from random import randrange

# cria o tabuleiro
board = [[1, 2, 3],
         [4, "X", 6],
         [7, 8, 9]]


def display_board(board):
    print("+-------+-------+-------+")
    for row in board:
        print("|       |       |       |")
        print(f"|   {row[0]}   |   {row[1]}   |   {row[2]}   |")
        print("|       |       |       |")
        print("+-------+-------+-------+")


def enter_move(board):
    while True:
        try:
            move = int(input("Digite seu movimento: "))

            if move < 1 or move > 9:
                print("Movimento inválido. Escolha um número de 1 a 9.")
                continue

            row = (move - 1) // 3
            col = (move - 1) % 3

            if board[row][col] in ["X", "O"]:
                print("Casa ocupada. Escolha outra.")
                continue

            board[row][col] = "O"
            break

        except ValueError:
            print("Digite um número válido.")


def make_list_of_free_fields(board):
    free = []

    for row in range(3):
        for col in range(3):
            if board[row][col] not in ["X", "O"]:
                free.append((row, col))

    return free


def victory_for(board, sign):

    # linhas
    for row in board:
        if row.count(sign) == 3:
            return True

    # colunas
    for col in range(3):
        if board[0][col] == sign and board[1][col] == sign and board[2][col] == sign:
            return True

    # diagonais
    if board[0][0] == sign and board[1][1] == sign and board[2][2] == sign:
        return True

    if board[0][2] == sign and board[1][1] == sign and board[2][0] == sign:
        return True

    return False


def draw_move(board):
    free = make_list_of_free_fields(board)

    if free:
        row, col = free[randrange(len(free))]
        board[row][col] = "X"


# jogo principal
while True:

    display_board(board)

    # jogada do usuário
    enter_move(board)

    display_board(board)

    if victory_for(board, "O"):
        print("Você ganhou!")
        break

    if len(make_list_of_free_fields(board)) == 0:
        print("Empate!")
        break

    # jogada do computador
    draw_move(board)

    if victory_for(board, "X"):
        display_board(board)
        print("Computador ganhou!")
        break

    if len(make_list_of_free_fields(board)) == 0:
        display_board(board)
        print("Empate!")
        break