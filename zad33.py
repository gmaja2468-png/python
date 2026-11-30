n = int(input())
liczby = []

for _ in range(n):
    liczby.append(int(input()))

    suma = 0
    for element in liczby:
        suma += element

srednia = suma / len(liczby)

print(f"Suma: {suma}")
print(f"Średnia: {srednia}")
