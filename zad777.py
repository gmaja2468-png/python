def dodatnie(liczby):
    wynik = []
    for element in liczby:
        if element > 0:
            wynik.append(element)
        return wynik

n = int(input())
oryginalna = []
for _ in range(n):
    oryginalna.append(int(input()))