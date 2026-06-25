import math
import time

def print_board(board):
    """Função para imprimir o tabuleiro do Sudoku."""
    size = len(board)
    for row in board:
        print(" ".join(str(num) if num != 0 else '.' for num in row))

def find_empty(board):
    """Encontra a próxima célula vazia no tabuleiro."""
    size = len(board)
    for i in range(size):
        for j in range(size):
            if board[i][j] == 0:
                return (i, j)
    return None

def valid(board, num, row, col):
    """Verifica se o número pode ser colocado na célula especificada."""
    size = len(board)
    block_size = int(math.sqrt(size))
    
    # Verifica a linha
    if num in board[row]:
        return False
    
    # Verifica a coluna
    if num in [board[i][col] for i in range(size)]:
        return False
    
    # Verifica o bloco
    start_row, start_col = block_size * (row // block_size), block_size * (col // block_size)
    for i in range(start_row, start_row + block_size):
        for j in range(start_col, start_col + block_size):
            if board[i][j] == num:
                return False
    
    return True

def is_valid_initial(board):
    """Verifica se o tabuleiro inicial é válido (sem duplicatas)."""
    size = len(board)
    block_size = int(math.sqrt(size))
    
    def check_block(block):
        nums = [num for num in block if num != 0]
        return len(nums) == len(set(nums))
    
    # Verifica linhas
    for i in range(size):
        if not check_block(board[i]):
            print(f"Erro na linha {i + 1}: {board[i]}")
            return False

    # Verifica colunas
    for j in range(size):
        coluna = [board[i][j] for i in range(size)]
        if not check_block(coluna):
            print(f"Erro na coluna {j + 1}: {coluna}")
            return False

    # Verifica blocos
    for i in range(block_size):
        for j in range(block_size):
            block = [board[x][y] for x in range(block_size*i, block_size*i + block_size) 
                                   for y in range(block_size*j, block_size*j + block_size)]
            if not check_block(block):
                print(f"Erro no bloco começando na linha {block_size*i + 1}, coluna {block_size*j + 1}")
                return False
    
    return True

def solve_sudoku(board):
    """Resolve o Sudoku usando o algoritmo DFS."""
    empty = find_empty(board)
    if not empty:
        return True
    
    row, col = empty
    size = len(board)
    
    for num in range(1, size + 1):
        if valid(board, num, row, col):
            board[row][col] = num
            
            if solve_sudoku(board):
                return True
            
            board[row][col] = 0  # Backtrack
    
    return False

# Exemplo de um Sudoku a ser resolvido
## Sudoku 9x9 valido
sudoku_board = [
    [0, 0, 5, 4, 0, 0, 0, 8, 0],
    [0, 0, 2, 0, 5, 0, 0, 0, 0],
    [3, 0, 0, 9, 0, 0, 0, 7, 5],
    [2, 1, 0, 0, 0, 7, 0, 3, 0],
    [0, 0, 7, 0, 0, 0, 2, 0, 0],
    [0, 9, 0, 2, 0, 0, 0, 4, 8],
    [1, 2, 0, 0, 0, 4, 0, 0, 7],
    [0, 0, 0, 0, 2, 0, 8, 0, 0],
    [0, 4, 0, 0, 0, 8, 9, 0, 0]
]

'''
## Sudoku incial invalido
sudoku_board = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0]
]
'''

'''
## Sudoku invalido
sudoku_board = [
    [5, 1, 6, 8, 4, 9, 7, 3, 2],
    [3, 0, 7, 6, 0, 5, 0, 0, 0],
    [8, 0, 9, 7, 0, 0, 0, 6, 5],
    [1, 3, 5, 0, 6, 0, 9, 0, 7],
    [4, 7, 2, 5, 9, 1, 0, 0, 6],
    [9, 6, 8, 3, 7, 0, 0, 0, 0],
    [2, 5, 3, 1, 8, 6, 0, 7, 4],
    [6, 8, 4, 9, 5, 7, 3, 0, 0],
    [7, 9, 1, 0, 3, 4, 0, 0, 8]
]
'''

'''
# Sudoku 16x16 valido
sudoku_board = [
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]
'''

# Verificar se o tabuleiro inicial é válido
if not is_valid_initial(sudoku_board):
    print("O Sudoku inicial é inválido.")
else:
    # Medir o tempo de execução
    start_time = time.time()
    solved = solve_sudoku(sudoku_board)
    end_time = time.time()

    # Mostrar o resultado
    print("Resultado final:")
    print_board(sudoku_board)
    
    if solved:
        print("Sudoku resolvido com sucesso!")
        print(f"Tempo para resolver: {end_time - start_time:.6f} segundos")
    else:
        print("O Sudoku não tem solução.")
