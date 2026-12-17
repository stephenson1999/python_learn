
maze = [
    [0, 0, 1, 0],
    [1, 0, 1, 0]
]

row = 0
col = 0

while row < len(maze):

    if maze[row][col] == 1:
        print("Found one!")
        
    col += 1

    if col == len(maze[0]):
        col = 0
        row += 1
