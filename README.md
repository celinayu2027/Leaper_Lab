# Leaper Lab

Which piece can get to each square first?

Leaper Lab draws **generalized Voronoi diagrams** on a chessboard. Distance is measured in jumps, and you can give each piece its own way of jumping.

https://celinayu2027.github.io/Leaper_Lab/

[**Try Leaper Lab →**](https://celinayu2027.github.io/Leaper_Lab/)

## Simulation Preview

Here’s a race between two pieces on an 8 × 8 board. I’ll call their starting points **seeds**. Count from (0, 0) in the bottom-left corner, going right for x and up for y.

| Seed | Starting position | Jump |
| --- | --- | --- |
| A | (0, 0) | (1, 2) |
| B | (7, 5) | (2, 3) |

Each square takes the color of the seed that can reach it in fewer jumps. Mint means A wins, purple means B wins, and gold marks a tie. Watch for the dots on the squares that change color at each step.

![Simulation Preview](assets/demo.gif)

[Preview setup (JSON)](examples/preview.json)

The preview uses gold for ties. In the [live simulator](https://celinayu2027.github.io/Leaper_Lab/), look for white.

## The Inspiration

I’ve played chess for years, and I still love it. I’m used to looking at a knight and seeing the squares it can attack. It took me a little longer to appreciate how awkward it is for a knight to get to the square right next door.

When I learned about Voronoi diagrams, I started picturing one on a chessboard. In an ordinary Voronoi diagram, you give each point to the nearest seed.

I wanted to see what “nearest” would look like to a knight. Then I wondered what would happen if the other piece had a completely different jump.

I built Leaper Lab so I could change one rule at a time and watch what happened to the colors.

## Chessboard Curiosities

Here are three things you can try with the same piece. It's called a **(3, 4)-leaper**. Think of a knight, but swap its usual 1 and 2 for 3 and 4.

### Seventeen moves to the next square

Put the leaper in the bottom-left corner of a board with seven rows and eight columns. Try to get it to the square immediately to its right.

The shortest route takes **17 moves**.

See if you can tell where the leaper is headed just before the last jump.

![Seventeen Moves](assets/seventeen.gif)

### One extra column changes everything

Now take away the rightmost column. The start and finish are still there, right next to each other. But you can’t get from one to the other anymore.

On the left, each color marks a separate group of squares. Start on light blue and you’re stuck on light blue.

On the right, watch how far you can get from that same corner once the extra column is back.

![One Extra Column](assets/one-column.gif)

### The forbidden square

Did you notice the one gold square in the middle of the smaller board?

Try starting there. You have three squares of room on either side, and every jump needs four in at least one direction. All eight jumps miss the board by exactly one square.

![The Forbidden Square](assets/forbidden.gif)

Here’s the part I like best. Every jump works in reverse. So if you can’t jump out of that square, you can’t jump into it either.

## How It Works

### What counts as one jump?

Pick two whole numbers `a` and `b` with `1 ≤ a < b`.

Move `a` squares horizontally and `b` vertically, or swap them. You can go in either direction along each axis. Only the landing square has to be on the board.

An ordinary knight is a `(1, 2)`-leaper. Here are its eight choices from (3, 3). Each jump starts back at A.

![Eight Possible Jumps](assets/eight-jumps.gif)

### Who gets the square?

Look at the circled square at (2, 3). A is much closer on the board. Would you give it to A?

![Two Seeds](assets/two-seeds.gif)

A goes one square right and two up. B goes three left and two down.

**One jump each.**

That’s why the square turns white.

The same comparison happens on every square.

- Whoever gets there in the fewest jumps wins.
- If several seeds share the shortest distance, they tie.
- A black square is still waiting for its first visit. If it stays black at the end, nobody can get there.

## Gallery

### 01 · The Butterfly Effect

Keep an eye on the corners.

I moved B one square to the right, from (32, 30) to (33, 30). Both pieces still jump (1, 4).

![The Butterfly Effect](assets/butterfly.gif)

How much of the board would you guess changed?

The last frame marks every change in gold, including squares that gained or lost a tie.

That’s **2,211 out of 3,721 squares**.

[Before](examples/butterfly-before.json) · [After](examples/butterfly-after.json)

### 02 · A World of Symmetry

Eight identical (3, 4)-leapers start in a ring.

Watch the little patch of empty space in the middle as the colors close in.

![A World of Symmetry](assets/symmetry.gif)

[Eight seeds on a ring](examples/symmetry.json)

### 03 · Different Rules, Same Board

I left the four seeds exactly where they were and changed the jump for all four at once.

The straight edges in the first map don’t last long.

![Different Rules, Same Board](assets/rules.gif)

When you get to (1, 8), pick a square near a corner and see if you can guess who owns the square beside it.

[(1, 2)](examples/rules-1-2.json) · [(2, 3)](examples/rules-2-3.json) · [(3, 4)](examples/rules-3-4.json) · [(1, 4)](examples/rules-1-4.json) · [(1, 6)](examples/rules-1-6.json) · [(1, 8)](examples/rules-1-8.json)

### 04 · A Mathematical Kaleidoscope

This time the jump stays at (1, 4).

The eight seeds move out from the center and back again, each landing on the nearest square to its spot on the ring.

Every frame is a finished map.

![A Mathematical Kaleidoscope](assets/kaleidoscope.gif)

[Small ring](examples/kaleidoscope-12.json) · [Middle ring](examples/kaleidoscope-28.json) · [Large ring](examples/kaleidoscope-44.json)

## Features

### Open a board from this README

Choose a setup link, click **Download raw file** on GitHub, then use **Open JSON** in [Leaper Lab](https://celinayu2027.github.io/Leaper_Lab/).

This replaces the current board, so save it first if you want to keep it. Each file stores one setup. **Replay** shows how the colors spread from those starting positions.

Here are four more setups from above.

- [The 17-jump board](examples/seventeen.json)
- [Four separate groups](examples/four-groups.json)
- [The isolated center](examples/forbidden.json)
- [The one-jump tie](examples/two-seeds.json)

### Controls

| What you want to do | How to do it |
| --- | --- |
| Start fresh | Set **Rows** and **Columns**, then click **Apply**. Enter `a` and `b` and click an empty square to add a seed. |
| Change one thing | Drag a seed’s ring, or select it in **Live statistics**, edit its jump and click **Update**. |
| Surprise yourself | Set **Count** and click **Add random**. Leave both jump fields empty to randomize the rules too. |
| Slow it down | Click **Replay**, then use **Play**, **Pause**, **Step** or the slider. |
| Check a square | Hover over it to compare distances. An ∞ means that seed can’t reach it. |
| Hide the white squares | **Hide ties** shows the color of the lowest-numbered tied seed. The statistics still count ties separately. |
| Keep a result | **Save JSON** saves the setup. **PNG** saves the current colors without markers. **CSV** gives the final distances, with −1 for unreachable squares. |

## Behind the Simulation

Back to the ordinary knight.

From the bottom-left corner, how many jumps does it take to get one square to the right?

![Breadth-First Search](assets/bfs-layers.gif)

Look for the **3** next to the **0**.

One way there is

(0, 0) → (1, 2) → (3, 1) → (1, 0).

[Open the knight setup](examples/knight-layers.json)

The numbers come from **breadth-first search (BFS)**.

Think of each square as a vertex and each legal jump as an edge. Start by labeling the seed 0. Label its neighbors 1, then their unmarked neighbors 2, and keep going until there’s nowhere new to jump.

One detail matters when the pieces jump differently.

A square can belong to A and still be a useful stop on B’s shortest route somewhere else. Colors don’t block movement.

Leaper Lab runs a separate search for each seed and compares the distances afterward.

With $k$ seeds on an $m \times n$ board, each search checks at most eight jumps per square.

- Time complexity — $O(kmn)$
- Space complexity — $O(kmn)$

Keeping those distance maps is what lets you inspect every seed’s distance with a hover.

## Running Locally

You’ll need Python 3 and a browser. The three Python files use only the standard library.

```sh
git clone https://github.com/celinayu2027/Leaper_Lab.git
cd Leaper_Lab
python Leaper_Web_Main.py
```

If your system uses `python3` or `py`, use that command in the last line.

You can also download the repository ZIP from **Code → Download ZIP**, extract it and run the last command in that folder.

The script writes `index.html` and opens it in your browser. Run it again after editing the Python files.

### Project Structure

| File | What’s inside |
| --- | --- |
| [Leaper_Web_Main.py](Leaper_Web_Main.py) | Assembles the page and opens it locally. |
| [Leaper_Web_Content.py](Leaper_Web_Content.py) | The text, explanations and instructions you see on the page. |
| [Leaper_Web_Simulation.py](Leaper_Web_Simulation.py) | The interface and the JavaScript that calculates distances, draws the board and handles the controls. |
| [assets](assets/) | Animations used in this README. |
| [examples](examples/) | Downloadable simulation configurations. |

## About Me & Acknowledgements

I’m Celina. I love chess and graph theory.

One of my favorite things about this project is how often I end up asking, “Wait, what if I move it just one square?”

I worked with AI to build Leaper Lab. I put together the project outline, came up with the mathematical ideas I wanted to explore and chose what to test. AI helped me write the code and turn the experiments into animations. I reviewed its work and asked for changes when something didn’t look right.

If you find a board that does something strange, I’d love to see it.

[Open an issue](https://github.com/celinayu2027/Leaper_Lab/issues) with a screenshot and the seed positions and jumps so I can recreate it.

## Further Reading

- [Voronoi Diagrams in the Knight Metric](https://beanway.me/posts/knights/voronoi) explores what happens when all the pieces share a jump rule. A good companion to the third gallery animation.

- Donald Knuth’s [Leaper Graphs](https://arxiv.org/abs/math/9411240) looks at which boards a leaper can get around.

- Nikolai Beluhov’s [The Second Leaper Theorem](https://arxiv.org/abs/1706.08845) is worth a look if the isolated center caught your eye.
