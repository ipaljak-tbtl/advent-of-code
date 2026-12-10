ids = {}

for id in map(int, open(0)):
    ids[id] = ids.get(id, 0) + 1

a, b, c = sorted(ids.items(), key=lambda kv: kv[1])[-3:]
print(a[0] * b[0] * c[0])
