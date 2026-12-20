# ==================================================
# Leaper Lab
# Website Content
# ==================================================


# ==================================================
# 1. About
# ==================================================

about = """

What does “nearest” mean to a chess knight?

A knight can reach some squares in a single move, yet it needs more than one move to reach a square right next to it. A standard knight is a (1, 2)-leaper. It jumps two squares along one axis and one along the other. What patterns emerge if we let each leaper jump differently and measure distance by the fewest jumps needed to reach a square?

Leaper Lab is an interactive mathematical simulator that visualizes generalized Voronoi diagrams on a chessboard. You can place two or more starting points, called seeds, on the board and give each one its own movement rule. If one seed can reach a square in fewer jumps than any other, the square takes that seed’s color. Ties appear in white by default. Press Replay to watch the map grow.


Why I built this

I play chess and enjoy studying graphs. While exploring generalized knight moves, I started wondering what a Voronoi diagram would look like if every seed could move differently. I wanted to change one rule at a time and watch the boundaries move.

I designed the mathematical experiments and collaborated with AI to write and test the code.

""".strip()


# ==================================================
# 2. Mathematics
# ==================================================

mathematics = """

The Voronoi idea

In an ordinary Voronoi diagram, each site gets the points closest to it. Here, each seed measures distance using its own set of legal jumps.


The leaper graph

Each square is a vertex. An edge joins two squares if a single legal jump connects them. For integers 1 ≤ a < b, the possible changes in coordinates are

(±a, ±b) or (±b, ±a).

Choose the signs independently. A jump must land on the board. It can pass over other seeds and their territories.


Who owns a square?

Let dᵢ(v) be the minimum number of jumps from seed i to square v using that seed’s moves. If the seed cannot reach v, set dᵢ(v) = ∞.

• One seed has the smallest finite distance → it owns the square.

• Several seeds share the smallest finite distance → a tie.

• All distances are infinite → the square is unreachable.


How BFS works

Breadth-first search (BFS) starts at distance 0 and visits squares in order of increasing distance. We run it independently for each seed, then compare distances. At step t, the animation shows all squares that at least one seed can reach in at most t jumps.


An experiment you can repeat

On a 101 × 101 board, give both seeds the move (1, 6). Keep A at (40, 46). Move B one square to the right at a time.

B at (60, 54) → 2,061 tied squares
B at (61, 54) → 0 tied squares
B at (62, 54) → 1,485 tied squares


A question to investigate

Imagine coloring the board like a chessboard. If two seeds start on squares of the same color and use different moves, must there be a tied square? Assume both leaper graphs are connected and every jump takes a leaper from a light square to a dark one or vice versa.

The experiment above uses the same move for both seeds. It does not settle this question.


Further reading

Donald E. Knuth, “Leaper Graphs” (1994).
https://arxiv.org/abs/math/9411240

“Voronoi Diagrams in the Knight Metric” (2023).
https://beanway.me/posts/knights/voronoi

A. González, C. Hernando, and M. Mora, “The Equidistant Dimension of Graphs” (2021).
https://arxiv.org/abs/2107.10805

""".strip()


# ==================================================
# 3. How to Use
# ==================================================

how_to_use = """

Create a board

Enter Rows (m) and Columns (n), then click Apply. The bottom-left square is (0, 0). Count x to the right and y upward.

0 ≤ x < n
0 ≤ y < m


Add and edit seeds

Enter two whole numbers with 1 ≤ a < b. Click an empty square to place a seed, or enter x and y and click Add seed. Add another seed at a different location to compare territories.

Drag a ring to move a seed. To change its coordinates or moves, select its row in Live statistics, edit the values and click Update. Delete removes the selected seed.

Clear seeds removes all seeds but keeps the board size. Reset all clears the board and restores the default settings. Both buttons ask for confirmation.


Try random positions

Enter the number of seeds in Count and click Add random. Fill in a and b to use the same movement rule for all new seeds. Clear both fields to randomize the moves too. Existing seeds stay in place.


Read the colors

By default, each seed’s color marks the squares it owns outright. White squares are ties. Black squares have not yet been reached. If they stay black at the end, no seed can reach them.

Click Hide ties to color each tied square using the lowest-numbered tied seed. Click Show ties to restore the white squares. The statistics still count ties separately.


Watch the search

After an edit, the map shows the final result. Click Replay to start at step 0. Use Play, Pause, Step or the slider to explore the animation. A shorter delay makes it faster.


Read the statistics

Hover over a square to see each seed’s shortest distance to it. The symbol ∞ means that seed cannot reach the square.

Distances always show the final calculation.

At the displayed step, Cells shows how many squares each seed owns outright. Share shows that count as a percentage of the entire board.


Save your work

Save JSON stores the board size, positions and moves.

Open JSON restores them and replaces the current board.

PNG saves the current map colors without controls or markers.

CSV exports the final result for every square, including each seed’s distance. A distance of −1 means unreachable.

""".strip()
