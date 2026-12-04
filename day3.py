forest = []
with open("input3.txt", "r") as file:
    for line in file:
        forest.append(line.strip())

H = len(forest)
W = len(forest[0])
tree_count = 0

for r in range(H):
    for c in range(W):
        if forest[r][c] == "#":
            for dr in range(0, H):
                if c - dr < 0:
                    break
                for dc in range(1, W):
                    if r + dr + dc >= H or c + dc >= W:
                        break
                    if (
                        forest[r + dr][c + dc] == "#"
                        and forest[r + dc][c - dr] == "#"
                        and forest[r + dr + dc][c + dc - dr] == "#"
                    ):
                        tree_count += 1

print(tree_count)
