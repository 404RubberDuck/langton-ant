# B.1 The first lap
from pathlib import Path

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

rows = Path(__file__).with_name("board.txt").read_text().splitlines()
assert len(rows) == 86
S = set()
for i, row in enumerate(rows):
    assert len(row) == 78 and set(row) <= {".", "X"}
    for j, cell in enumerate(row):
        if cell == "X":
            S.add((j - 38, 46 - i))
assert len(S) == 741

def step(p, d, turn):
    x, y = p
    a, b = d
    u, v = (-b, a) if turn == "L" else (b, -a)
    return (x + u, y + v), (u, v)

# Record each square before turning, flipping and moving.
black = S.copy()
site, word = [], ""
p, d = (-8, 40), (0, 1)
for i in range(2488):
    site.append(p)
    if p in black:
        turn = "L"
        black.remove(p)
    else:
        turn = "R"
        black.add(p)
    word += turn
    p, d = step(p, d, turn)
assert (p, d) == ((-10, 42), (0, 1))

# Read the three blocks from the record.
B, V = word[:303], word[-32:]
# The other three corners start at steps sw, se and ne.
sw = len(B + V * 11)
se = sw + len(B + V * 9)
ne = se + len(B + V * 9)
A = word[ne:ne + 363]
assert V == "RRRLRLLLLRRRRLRLLLLRLRRRRLLLLRLR"
assert word == B + V*11 + B + V*9 + B + V*9 + A + V*9
assert V[:15] == B[:15] and (V[15], B[15]) == ("L", "R")

# Trace each block from the origin facing north (Figure 2).
def motion(block):
    p, d = (0, 0), (0, 1)
    for turn in block:
        p, d = step(p, d, turn)
    return p, d

assert motion(V) == ((-4, 0), (0, 1))
assert motion(B) == ((-24, -5), (-1, 0))
assert motion(A) == ((-34, -7), (-1, 0))

# B.2 Each corner and the connector on either side
# The last two entries give the signs of x and y in this quarter.
corners = [(0, B, -1, 1), (sw, B, -1, -1),
           (se, B, 1, -1), (ne, A, 1, 1)]
for start, block, sx, sy in corners:
    first = start - len(V)
    stop = start + len(block) + len(V)
    for i in range(first, stop):
        # Negative indices select the last V of this same lap.
        x, y = site[i]
        assert sx * x >= 3 and sy * y >= 3

# B.3 The enlarged copy and the 100 extra black squares
def f(z):
    x, y = z
    old_x = x + 2 if x < 0 else x - 2
    old_y = y + 2 if y < 0 else y - 2
    return old_x, old_y

# Try the four squares that could have (x, y) as partner.
E = set()
for x, y in S:
    for u in (x - 2, x + 2):
        for v in (y - 2, y + 2):
            if f((u, v)) == (x, y):
                E.add((u, v))
assert E.issubset(black)
D = black - E
assert (len(E), len(black), len(D)) == (773, 873, 100)
# Some of the 100 were black at the outset.
assert D.intersection(S)

# B.4 The partners of the diamonds and of all the dots
U = set(site)
dots = set()
new_dots = {f(z) for z in D}
while new_dots:
    dots.update(new_dots)
    new_dots = {f(z) for z in new_dots} - dots

assert len(dots) == 1012
assert dots.isdisjoint(U)
assert all(f(z) in dots for z in D.union(dots))
print(len(S), len(E), len(black), len(D), len(dots))
