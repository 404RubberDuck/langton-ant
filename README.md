# Langton's ant need not build a highway

Benjamin Gundersen · [Paper (PDF)](paper.pdf)

Langton's ant turns right on a white square and left on a black one. It flips the color of that square, then takes one step forward.

On an all-white grid, the ant eventually repeats a block of 104 turns forever, tracing a diagonal strip called a *highway*. The [highway conjecture](PROBLEM.md) predicts the same highway whenever only finitely many squares start black.

[This board with 741 black squares](board.txt) is a counterexample. The ant traces an expanding square spiral. **Its turns never become periodic.**

<p align="center">
  <a href="assets/spiral.svg"><img src="assets/spiral.svg" width="492" alt="The ant winds around four corners, starting in red near the center and reaching farther out on each lap, through gold and teal to deep blue."></a><br>
  <em>The first 16 laps, from red to blue. The line traces all 55,168 steps.</em>
</p>

## How the spiral grows

One lap takes the ant around all four corners. The first takes 2,488 steps. Each new lap adds a 32-step stretch to each side, for 128 extra steps.

The proof compares laps of different lengths **one square at a time**. List the turns the ant makes at any square during the second lap. On the first lap, the same turns occur in the same order two rows and two columns away.

A square changes color only when the ant visits it. By matching these lists on successive laps, we can prove by induction that the colors left by each lap force every turn of the next.

However long you wait, you can still find a left turn and a right turn exactly 104 steps apart. A separate argument proves this for every proposed period.

## One lap in Python

In [board.txt](board.txt), each `X` marks a black square. All other squares are white. Start the ant facing up on row 7, column 31, counting from 1 at the top left. This is `(-8, 40)` in the paper.

From the repository root, run [the checker from Appendix B](check.py) with Python 3. It uses only the standard library.

```sh
python3 check.py
```

Expected output

```text
741 773 873 100 1012
```

The board starts with **741** black squares. Enlarging the pattern as in Section 3 gives **773**. After the first lap the board has **873** black squares, exactly that larger pattern plus **100** more.

The checker also verifies that the first lap misses all **1,012** squares marked by dots in Figure 5. The proof uses this fact to show that every later lap misses the 100 extra squares.

## The proof in Lean 4

Lean checks the proof independently of Python. It uses [the same grid](lean/Corner/Grid.lean), shifted so the ant starts at the origin.

With [elan](https://github.com/leanprover/elan) and Git installed, run the following from the repository root to fetch the prebuilt Mathlib cache and check the proof.

```sh
cd lean
lake exe cache get
lake build
```

[Challenge.lean](lean/Challenge.lean) states the conjecture. In [Main.lean](lean/Corner/Main.lean), `Ant.theorem1` describes every step of the spiral and rules out every eventual period. `Ant.not_highwayConjecture` gives the formal disproof. The build prints the [main statements and their axiom dependencies](lean/Corner.lean).

**Proof guide**

1. [Run the first lap](lean/Corner/Record.lean) and [match visits on successive laps](lean/Corner/Comparison.lean).
2. [Show that later laps miss the 100 extra squares](lean/Corner/Dots.lean).
3. [Prove every lap by induction](lean/Corner/Induction.lean) and [rule out every period](lean/Corner/Period.lean).

---

AI agents played a central role in the discovery, proof, formalization, checks and writing. The [paper](paper.pdf) describes their contributions on page 10.
