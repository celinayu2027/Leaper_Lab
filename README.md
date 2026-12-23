# Leaper Lab

An interactive mathematical simulator for exploring generalized
Voronoi diagrams on a chessboard, where each seed can follow
its own movement rules.

https://celinayu2027.github.io/Leaper_Lab/

[**Try Leaper Lab →**](https://celinayu2027.github.io/Leaper_Lab/)

## Simulation Preview

Let's start with an example on an 8 × 8 chessboard.

Two seeds are placed on the board, each following a different
movement rule.

| Seed | Starting Position | Movement Rule |
|------|-------------------|---------------|
| A | (0, 0) | (1, 2) |
| B | (7, 5) | (2, 3) |

At each step, newly reached squares are colored according to
which seed can reach them in fewer moves.

- 🟢 Green — Seed A reaches the square first.
- 🟣 Purple — Seed B reaches the square first.
- 🟡 Yellow — Both seeds reach the square in the same number of moves.

![Leaper Lab Simulation](demo.gif)
