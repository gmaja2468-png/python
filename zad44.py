n = int(input())
liczby = []
for _ in range(n):
    liczby.append(int(input()))
dodatnie = []
for element in liczby:
    if element > 0:
        dodatnie.append(element)
print(f"Dodatnie: {dodatnie}")
print(f"Liczba dodatnich: {len(dodatnie)}")
