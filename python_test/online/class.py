'''actions = []
for n in range(3):
    actions.append(lambda: n)

print([fn() for fn in actions])'''

'''def steps():
    yield 10
    yield 20
    yield 30

values = steps()
print(next(values))  # 10
for value in values:
    print(value)     # 20, then 30'''


'''values = (n * 10 for n in range(3))
print(next(values))
print(list(values))
print(list(values))'''

'''name = "Mia"
score = 72

print("{} scored {}".format(name, score))
print(f"{name} scored {score}")

# Mia scored 72
# Mia scored 72'''

'''name = "Tea"
price = 4.5
discount = 0.2

data = ["Tea", 4.5, 0.2]
print("{} | ${:.2f} | {:.0%}".format(*data))
'''
names = ["Mia", "Leo", "Ana", "Tui"]
scores = [72, 45, 80, 50]

# Expected output
# 1. Ana: 80
# 2. Mia: 72
# 3. Tui: 50

pairs = zip(names, scores, strict=True)
filtered = [p for p in pairs if p[1] >= 50]
sorted = sorted(filtered, key=lambda x: x[1], reverse=True)
for i, p in enumerate(sorted, 1):
    print(f"{i}. {p[0]}: {p[1]}")