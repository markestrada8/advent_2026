from collections import Counter

data = []
with open("data_01.txt", "r") as f:
    for line in f.readlines():
        data.append(line.strip())

id_freqs = Counter(data)

sorted_freqs = sorted(id_freqs.items(), key=lambda item: item[1], reverse=True)

result1 = 1
for id, freq in sorted_freqs[:3]:
    result1 *= int(id)

print(result1)

result2 = 1
for id, freq in sorted_freqs[-3:]:
    result2 *= int(id)

print(result2)


