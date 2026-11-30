n = int(input())
liczby = []

for _ in range(n):
    liczby.append(int(input()))

najwieksza = liczby[0]
for element in liczby:
    if element > najwieksza:
        najwieksza = element

print(f"Największa: {najwieksza}")