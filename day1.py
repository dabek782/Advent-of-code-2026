ids = []
with open("example.txt", "r") as file:
    for f in file:
        n = f.strip()
        ids.append(int(n))

num_ids = {}
for id in ids:
    if id not in num_ids:
        num_ids.update({id: 1})
    else:
        num_ids[id] += 1
asc_num_ids = [k for k, v in sorted(num_ids.items(), key=lambda i: i[1])]

res = 1
for i in range(0, 3):
    res = res * asc_num_ids[i]
print(res)
