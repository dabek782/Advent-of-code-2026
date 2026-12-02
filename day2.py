text = ""
with open("input2.txt", "r") as file:
    text = file.read().strip()
pattern = ["r", "o", "y", "g", "b", "v"]
best_order = ["r", "v", "b", "g", "y", "o"]
start_point = pattern[0]
l = list(text)
step = 0
index_pattern = 0
new_program = ""
for color in best_order:
    c = l.count(color)
    new_program += color * c
print(new_program)
for let in new_program:
    if pattern[index_pattern] == let:
        step += len(pattern)
        print(step)
    while pattern[index_pattern] != let:
        step += 1
        index_pattern += 1
        if len(pattern) == index_pattern:
            index_pattern = 0
            print(step)
print(step)
