maze = [int(input("Enter a number: ")) for n in range(10)]
moves = [input("Enter a < or >: ") for n in range(5)]

rightnow = 0
num = 0
while True:
    move = moves[num]
    if move == "<":
        rightnow += 1
    elif move == ">" and rightnow - 1 is not -1:
        rightnow - 1
    break


print(maze)
print("You ended up in the", rightnow,"square.")





