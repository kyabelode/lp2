import heapq

# Goal State
goal = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]


# Heuristic Function (Manhattan Distance)
def heuristic(board):
    h = 0

    for i in range(3):
        for j in range(3):

            value = board[i][j]

            if value != 0:

                target_x = (value - 1) // 3
                target_y = (value - 1) % 3

                h += abs(i - target_x) + abs(j - target_y)

    return h


# Convert board to tuple
def board_to_tuple(board):
    return tuple(tuple(row) for row in board)


# Reconstruct Path
def reconstruct_path(path):
    for step in path:
        for row in step:
            print(*row)
        print()


# A* Algorithm
def a_star(start):

    pq = []

    heapq.heappush(
        pq,
        (heuristic(start), 0, start, [])
    )

    visited = set()

    while pq:

        f, g, board, path = heapq.heappop(pq)

        if board == goal:
            return path + [board]

        visited.add(board_to_tuple(board))

        # Find blank tile
        for i in range(3):
            for j in range(3):
                if board[i][j] == 0:
                    x, y = i, j

        # Possible moves
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dx, dy in directions:

            nx = x + dx
            ny = y + dy

            if 0 <= nx < 3 and 0 <= ny < 3:

                new_board = [row[:] for row in board]

                # Swap tiles
                new_board[x][y], new_board[nx][ny] = \
                    new_board[nx][ny], new_board[x][y]

                if board_to_tuple(new_board) not in visited:

                    heapq.heappush(
                        pq,
                        (
                            g + 1 + heuristic(new_board),
                            g + 1,
                            new_board,
                            path + [board]
                        )
                    )

    return None


# Input
print("Enter Initial Puzzle:")

start = [list(map(int, input().split())) for _ in range(3)]

# Solve Puzzle
solution = a_star(start)

if solution:

    print("\nSolution Path:\n")

    reconstruct_path(solution)

    print("Total Moves:", len(solution) - 1)

else:
    print("No Solution Found")

'''
3 2 1
4 5 6 
8 7 0
'''
