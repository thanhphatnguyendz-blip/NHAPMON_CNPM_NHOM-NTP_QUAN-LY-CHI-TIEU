
s = input()

max_count = 0
ky_tu = ""

for i in s:
    dem = s.count(i)
    if dem > max_count:
        max_count = dem
        ky_tu = i

print(ky_tu)
