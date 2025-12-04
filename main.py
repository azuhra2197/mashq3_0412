# 11
satrlar = ["apple", "banana", "anor", "olma", "ananas"]
natija = list(filter(lambda s: s.startswith('a'), satrlar))
print(natija)

# 12
import math

sonlar = [1, 2, 3, 4, 5]
faktoriallar = list(map(lambda x: math.factorial(x), sonlar))
print(faktoriallar)

# 13
sonlar = [1, 2, 3, 4, 5, 6]
juft_kv = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, sonlar)))
print(juft_kv)

# 14
satrlar = ["level", "python", "madam", "radar", "salom"]
palindromlar = list(filter(lambda s: s == s[::-1], satrlar))
print(palindromlar)

# 15
sonlar = [2, 3, 4, 5]
natija = list(map(lambda x: (x**3)/2 if x**3 % 2 == 0 else x**3, sonlar))
print(natija)
