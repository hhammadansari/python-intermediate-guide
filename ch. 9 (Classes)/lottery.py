from random import choice

og_lucky = [5, "n", 6, 94, 2, "e", 4, "f", "r", "s", 78, 61, 9, 44]
winner = []

for _ in range(4): ##
    lucky = og_lucky.copy()
    win = choice(lucky)
    lucky.remove(win)
    winner.append(win)

print(f"Congratulations, whoever have - {winner}\n")

my_ticket = [94, "s", 5, 44]

g = 0

while True:
    lucky = og_lucky.copy()
    winner = []

    for _ in range(4): ##
        win = choice(lucky)
        lucky.remove(win)
        winner.append(win)

    # analysis
    g += 1
    print(g)

    if winner == my_ticket:
        break

print(f"\nIt took {g} attempts for your ticket to match a random generator")