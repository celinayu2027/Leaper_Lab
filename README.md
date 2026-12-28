<div align="center">

# Leaper Lab

### Where Chess Meets Mathematics and Art

**What does distance look like to a knight?**

**Can a chess knight paint a landscape?**

[![Simulator](https://img.shields.io/badge/▶_Open_Simulator-00A896?style=for-the-badge)](https://celinayu2027.github.io/Leaper_Lab/#simulator)
[![Image Studio](https://img.shields.io/badge/🎨_Image_Studio-8957E5?style=for-the-badge)](https://celinayu2027.github.io/Leaper_Lab/#image-studio)

An interactive playground for exploring generalized Voronoi diagrams, graph theory, and mathematical art through chess-inspired movement rules.

</div>

---

## What's New — Image Studio

I originally built Leaper Lab to explore the patterns created by different chess pieces.

Then I started wondering if I could work backwards.

Instead of choosing the pieces and discovering what image they create, what if I started with an image and tried to find the pieces that could recreate it?

And that's how Image Studio began.

[**🎨 Try Image Studio →**](https://celinayu2027.github.io/Leaper_Lab/#image-studio)

### Turn Your Pictures into Mathematical Art

Upload a picture and watch thousands of chess knights gradually reconstruct it using their movement rules.

You can experiment with different numbers of seeds and see how the image changes.

| Number of Seeds | What You Might See |
|:---------------:|-------------------|
| 100 | Abstract shapes and large regions of color |
| 500 | Recognizable outlines |
| 2,000 | Emerging structures and details |
| 6,000 | More detailed mathematical artwork |
| 16,000 | A closer approximation of the original image |

How many knights does it take to paint a landscape?

The answer depends on the picture.

### How to Use Image Studio

1. Open **Image Studio**.
2. Choose one of the six built-in examples or upload your own picture.
3. Select a seed count.
4. Click **Seeds only** to reveal the starting positions.
5. Click **Show jumps** to watch the colors spread.
6. Click **Demo** to explore different levels of reconstruction.
7. Save your artwork as a PNG or export its configuration as JSON.

### Built-in Examples

- Aurora Ridge
- Amber Dunes
- Jade River
- Moon Bay
- Blue Agate
- Solar Current

### Keyboard Shortcuts

| Key | Function |
|:---:|----------|
| Space | Play or pause the demonstration |
| ← / → | Change the seed count |
| F | Enter or exit fullscreen |
| H | Show or hide the seed counter |
| Esc | Exit fullscreen |

### How Does It Work?

Image Studio uses the same mathematical idea behind Leaper Lab, but approaches it from a different direction.

- The original image is sampled onto a rectangular grid.
- An algorithm selects starting positions for the seeds.
- Additional seeds are introduced to reduce color reconstruction error and improve spatial coverage.
- Each seed follows the standard (1, 2) knight movement rule.
- A multi-source Breadth-First Search determines which seed reaches each square first.
- Each resulting region receives the average color of its corresponding pixels in the sampled image.

When multiple seeds reach a square in the same number of jumps, priority is given to the earlier seed.

The result is an approximation of the original image constructed through knight-move Voronoi regions.

**All image processing happens locally in your browser. Your pictures are not uploaded to a server.**

---

## Two Modes, One Mathematical Idea

| Feature | Simulator | Image Studio |
|---------|:---------:|:------------:|
| Custom board dimensions | ✓ | Automatic |
| Multiple seeds | ✓ | ✓ |
| Different movement rules for each seed | ✓ | |
| Automatic image reconstruction | | ✓ |
| Upload your own pictures | | ✓ |
| Animated expansion | ✓ | ✓ |
| PNG export | ✓ | ✓ |
| JSON import and export | ✓ | ✓ |
| CSV export | ✓ | |
| Individual seed inspection | ✓ | ✓ |
| Built-in landscape examples | | ✓ |

You can switch between the two modes using the buttons at the top of the website.

Both modes preserve their current state while the page remains open.

Save your work before refreshing or closing the page.

---

## Simulation Preview

Let's start with two pieces on an 8 × 8 chessboard.

Each piece has a starting position, called a seed, and its own movement rule.

Coordinates begin at (0, 0) in the bottom-left corner.

| Seed | Starting Position | Movement Rule |
|:----:|:-----------------:|:-------------:|
| A | (0, 0) | (1, 2) |
| B | (7, 5) | (2, 3) |

Each square takes the color of the seed that can reach it in the fewest jumps.

Watch how the board changes with each step.

<div align="center">
  <img src="./assets/demo.gif" alt="Leaper Lab Simulation Preview" width="850">
</div>

<br>

🟢 **Mint** — Seed A arrives first.

🟣 **Purple** — Seed B arrives first.

🟡 **Gold** — Both seeds arrive in the same number of jumps.

The live simulator displays ties in white by default.

[Download this configuration](./examples/preview.json)

---

## The Inspiration

I've been playing chess for years, and I still love it.

When I look at a knight, I can usually tell right away which squares it can attack. What I rarely think about during a game is how many moves it would take to reach all the other squares.

Even the square right next to it can be surprisingly difficult to reach.

When I first came across Voronoi diagrams, I started wondering what they would look like on a chessboard.

In an ordinary Voronoi diagram, each region belongs to the closest seed.

But what if we measured distance by the minimum number of knight moves instead?

And what if each piece had its own way of moving?

I wanted to see what would happen, so I built Leaper Lab.

What I didn't expect was how beautiful some of the resulting patterns would be.

---

## Chessboard Curiosities

Before getting into the simulator itself, here are a few things I find fascinating about generalized knights.

For all three examples, we'll use a **(3, 4)-leaper**.

Imagine an ordinary chess knight, but replace its usual movement of one square and two squares with three squares and four squares.

### Seventeen Moves to the Next Square

Place a (3, 4)-leaper in the bottom-left corner of a 7 × 8 chessboard.

Its destination is the square immediately to its right.

How many moves do you think it needs?

<div align="center">
  <img src="./assets/seventeen.gif" alt="Seventeen Moves to the Next Square" width="850">
</div>

<br>

**Seventeen.**

And that's the shortest possible route.

The two squares are sitting right next to each other.

### One Extra Column Changes Everything

Now remove the rightmost column.

The starting square is still there. So is the destination.

But suddenly, there is no way to get from one to the other.

<div align="center">
  <img src="./assets/one-column.gif" alt="One Extra Column Changes Everything" width="850">
</div>

<br>

On the 7 × 7 board, the squares fall into four separate groups.

A leaper starting in one group can never reach a square in another.

Add just one column, and all 56 squares become connected.

Same piece. Same movement rule. One extra column.

### The Forbidden Square

Did you notice the little gold square in the middle of the previous board?

Let's put the leaper there.

<div align="center">
  <img src="./assets/forbidden.gif" alt="The Forbidden Square" width="850">
</div>

<br>

Every possible jump lands outside the board.

The leaper is trapped.

And since every legal jump can be reversed, no leaper starting anywhere else on the board can ever reach that square either.

---

## How It Works

### Meet the Leaper

An ordinary chess knight is a (1, 2)-leaper.

A generalized leaper follows the same idea, except that we get to choose the two numbers.

Given two positive integers $a$ and $b$, where $a < b$, a leaper can move by

$$
(\pm a,\pm b), \quad (\pm b,\pm a)
$$

The signs can be chosen independently.

This gives up to eight possible moves, depending on the position of the piece and the size of the board.

<div align="center">
  <img src="./assets/eight-jumps.gif" alt="Eight Possible Leaper Moves" width="850">
</div>

### Who Gets the Square?

Imagine two seeds with different movement rules.

One is an ordinary chess knight. The other is a (2, 3)-leaper.

Which one will reach the circled square first?

<div align="center">
  <img src="./assets/two-seeds.gif" alt="Two Seeds Competing for a Square" width="850">
</div>

<br>

They both get there in one jump.

That's why the square turns white.

Leaper Lab makes the same comparison for every square on the board.

| Color | Meaning |
|------|---------|
| Seed color | One seed reaches the square in fewer jumps than every other seed. |
| White | Two or more seeds share the shortest distance. |
| Black | No seed has reached the square yet. |

If a square remains black after the simulation finishes, it is unreachable from every seed.

### The Mathematics

Suppose we have $k$ seeds.

Each seed is described by four numbers.

$$
S_i=(x_i,y_i,a_i,b_i)
$$

Here, $(x_i,y_i)$ is its starting position and $(a_i,b_i)$ is its movement rule.

Each seed can have its own values of $a_i$ and $b_i$.

For any square $P$, let $d_i(P)$ be the minimum number of jumps required for seed $i$ to reach it.

The shortest distance to that square is

$$
D(P)=\min_{1\leq i\leq k}d_i(P)
$$

If exactly one seed achieves this finite minimum, the square belongs to that seed.

If several seeds achieve it, the square is a tie.

If every distance is infinite, the square is unreachable.

---

## Gallery

Sometimes I start a simulation with a particular question in mind.

Other times, I just change a few numbers to see what happens.

These are some of the patterns I wanted to keep.

### 01 · The Butterfly Effect

What happens if we move just one seed by a single square?

Both seeds are (1, 4)-leapers on a 61 × 61 board.

Seed A stays at (28, 30).

Seed B moves from (32, 30) to (33, 30).

Keep an eye on the corners.

<div align="center">
  <img src="./assets/butterfly.gif" alt="The Butterfly Effect" width="650">
</div>

<br>

The last frame highlights every square that changed color.

**2,211 out of 3,721 squares changed.**

That's about 59.4% of the entire board.

All because one seed moved one square.

[Before](./examples/butterfly-before.json) · [After](./examples/butterfly-after.json)

---

### 02 · A World of Symmetry

Eight seeds.

Eight identical movement rules.

A 101 × 101 chessboard.

<div align="center">
  <img src="./assets/symmetry.gif" alt="A World of Symmetry" width="650">
</div>

<br>

All eight seeds are (3, 4)-leapers arranged around the center of the board.

Watch the empty space in the middle as the colors gradually close in.

[Download configuration](./examples/symmetry.json)

---

### 03 · Different Rules, Same Board

This time, I kept the board and all four starting positions exactly the same.

The only thing I changed was how the pieces moved.

<div align="center">
  <img src="./assets/rules.gif" alt="Different Rules Same Board" width="650">
</div>

<br>

The first few patterns look fairly familiar.

Then the boundaries start getting a little strange.

By the time you reach the (1, 8)-leaper, try guessing the color of a square just by looking at its neighbors.

| Movement Rule | Configuration |
|:-------------:|:-------------:|
| (1, 2) | [Download](./examples/rules-1-2.json) |
| (2, 3) | [Download](./examples/rules-2-3.json) |
| (3, 4) | [Download](./examples/rules-3-4.json) |
| (1, 4) | [Download](./examples/rules-1-4.json) |
| (1, 6) | [Download](./examples/rules-1-6.json) |
| (1, 8) | [Download](./examples/rules-1-8.json) |

---

### 04 · A Mathematical Kaleidoscope

For this one, I arranged eight seeds around the center of a 101 × 101 board.

Every seed follows the same (1, 4) movement rule.

Then I gradually moved them farther away from the center and brought them back again.

<div align="center">
  <img src="./assets/kaleidoscope.gif" alt="A Mathematical Kaleidoscope" width="650">
</div>

<br>

Every frame is a newly calculated Voronoi diagram.

The movement rules never change.

Only the starting positions do.

[Small Ring](./examples/kaleidoscope-12.json) · [Medium Ring](./examples/kaleidoscope-28.json) · [Large Ring](./examples/kaleidoscope-44.json)

---

## Simulator Features

### Board Customization

- Choose the number of rows and columns.
- Place multiple seeds anywhere on the board.
- Give each seed its own movement rule.
- Drag seeds to new positions.
- Edit or remove individual seeds.
- Generate random configurations.

### Simulation Controls

| Control | Function |
|---------|----------|
| Play | Start or resume the animation. |
| Pause | Pause the simulation. |
| Step | Advance by one step. |
| Replay | Return to the beginning. |
| Speed | Adjust the animation speed. |
| Hide Ties | Hide the white tie squares. |
| Show Ties | Restore the tie squares. |

### Live Statistics

- View the number of squares owned by each seed.
- Compare territory percentages.
- Inspect the shortest distance from each seed.
- Identify tied and unreachable squares.

Hover over any square to see how far it is from each seed.

### Save and Export

| Format | Description |
|--------|-------------|
| PNG | Save the current board as an image. |
| JSON | Save or reload a configuration. |
| CSV | Export the final simulation data for further analysis. |

### Example Configurations

You can recreate the examples in this README using the simulator's **Open JSON** feature.

1. Choose a configuration below.
2. Click **Download raw file** on GitHub.
3. Open Leaper Lab.
4. Click **Open JSON** and select the downloaded file.
5. Click **Replay** to watch the simulation.

| Example | Configuration |
|---------|---------------|
| Simulation Preview | [Download](./examples/preview.json) |
| Seventeen Moves | [Download](./examples/seventeen.json) |
| Four Connected Components | [Download](./examples/four-groups.json) |
| The Forbidden Square | [Download](./examples/forbidden.json) |
| Two Competing Seeds | [Download](./examples/two-seeds.json) |
| Knight Distance Map | [Download](./examples/knight-layers.json) |

---

## Behind the Simulator

Let's go back to an ordinary chess knight.

Starting from the bottom-left corner of an 8 × 8 board, how many moves would it take to reach every other square?

<div align="center">
  <img src="./assets/bfs-layers.gif" alt="Breadth First Search Animation" width="850">
</div>

<br>

Look at the square immediately to the right of the starting position.

It takes three moves to get there.

One possible route is

$$
(0,0)\rightarrow(1,2)\rightarrow(3,1)\rightarrow(1,0)
$$

### Breadth-First Search

Leaper Lab uses **Breadth-First Search (BFS)** to calculate the shortest distances.

We can think of the chessboard as a graph.

- Each square is a vertex.
- Each legal jump is an edge.
- Every edge has a weight of one.

Starting from a seed, BFS explores all squares that can be reached in one jump, then two jumps, then three, and so on.

The first time a square is visited, we know its shortest distance from that seed.

### Why Run BFS Separately?

Different seeds can have different movement rules.

A square that belongs to Seed A might still be an important part of Seed B's shortest route to another square.

Owning a square doesn't prevent another piece from passing through it.

For this reason, the Simulator calculates the distance map of each seed independently before comparing the results.

### Simulator Complexity

For a board with $m$ rows, $n$ columns and $k$ seeds, each square has at most eight possible neighbors.

| Operation | Complexity |
|-----------|------------|
| BFS for one seed | $O(mn)$ |
| BFS for all seeds | $O(kmn)$ |
| Comparing distances | $O(kmn)$ |
| Storing distance maps | $O(kmn)$ |

### Why Image Studio Uses a Different Algorithm

Image Studio can work with thousands of seeds.

Since all seeds share the same knight movement rule, they can be placed into a single BFS queue at the beginning.

This is called **Multi-Source Breadth-First Search**.

Once the seed positions have been determined, the final territory assignment takes $O(mn)$ time on a connected board.

The seed selection and color optimization process requires additional computation.

---

## Running Locally

Leaper Lab can also be run locally using Python 3 and a web browser.

Python builds the webpage, while JavaScript runs the interactive simulations in your browser.

No additional Python packages are required.

### 1. Clone the repository

```bash
git clone https://github.com/celinayu2027/Leaper_Lab.git
```

### 2. Enter the project directory

```bash
cd Leaper_Lab
```

### 3. Run the main program

```bash
python Leaper_Web_Main.py
```

Depending on your system, you may need to use `python3` or `py` instead.

The program generates an `index.html` file and opens it in your default browser.

You can also download the repository directly from GitHub using **Code → Download ZIP**.

### Project Structure

| File | Description |
|------|-------------|
| [Leaper_Web_Main.py](./Leaper_Web_Main.py) | Builds the webpage and switches between modes. |
| [Leaper_Web_ImageStudio.py](./Leaper_Web_ImageStudio.py) | Handles image reconstruction, automatic seed placement, animations and built-in examples. |
| [Leaper_Web_Content.py](./Leaper_Web_Content.py) | Contains the written explanations and instructions. |
| [Leaper_Web_Simulation.py](./Leaper_Web_Simulation.py) | Contains the original simulation logic, interface and animation controls. |
| [assets](./assets/) | Animated demonstrations and visualizations. |
| [examples](./examples/) | Saved simulation configurations. |

---

## What's Next?

There are still many questions I would like to explore.

- What is the smallest number of seeds needed to reconstruct a recognizable image?
- Can different movement rules produce different artistic styles?
- Can we find better ways to select seed positions?
- What happens when each seed in Image Studio has its own movement rule?
- Which mathematical properties determine the symmetry of a pattern?
- Can we reconstruct moving images using leaper graphs?

I am particularly interested in exploring how much visual information can be represented using a small number of seeds.

There are still patterns I don't fully understand.

And honestly, that's one of my favorite things about this project.

---

## About Me

Hi, I'm Celina!

I love chess, mathematics, and especially graph theory.

One of my favorite things about working on Leaper Lab is how often I find myself asking, “Wait, what if I just change this one number?”

Sometimes nothing particularly interesting happens.

Sometimes I end up spending much longer than I intended looking at a chessboard.

I'm also interested in exploring what people can create with the help of AI, especially when mathematics, technology, and art come together.

I still have plenty of configurations left to explore.

If you happen to discover a particularly interesting pattern, I'd love to see it.

Feel free to [open an issue](https://github.com/celinayu2027/Leaper_Lab/issues) and share your board configuration or artwork.

---

## AI Usage

Leaper Lab was developed in collaboration with AI.

I provided the project ideas, mathematical background, experimental direction, and feature requirements.

I used ChatGPT to assist with programming, debugging, algorithm implementation, interface design, visualization, and documentation.

A lot of our collaboration involved going back and forth. I would suggest an idea, try it out, check the results, and make changes whenever something didn't work the way I expected.

The mathematical visualizations are calculated through programmed movement rules, graph algorithms, and color assignments.

Image Studio reconstructs pictures using knight-move distances and Voronoi regions. It does not require a generative AI model to process uploaded images.

---

## Further Reading

For anyone interested in exploring the mathematics behind generalized knights and Voronoi diagrams, here are a few interesting places to start.

- Donald E. Knuth (1994). [Leaper Graphs](https://arxiv.org/abs/math/9411240).

- Nikolai Beluhov. [The Second Leaper Theorem](https://arxiv.org/abs/1706.08845).

- [Voronoi Diagrams in the Knight Metric](https://beanway.me/posts/knights/voronoi).

---

## Copyright & Usage

Copyright © 2026 Celina Yu. All rights reserved.

Leaper Lab is freely available for everyone to explore and use through its website.

You are welcome to view the source code and share links to this project.

Except as permitted by applicable law or GitHub's Terms of Service, copying, modifying, redistributing, or commercially using the source code, original visualizations, or documentation requires prior written permission from the copyright holder.

For permission requests, please open a GitHub issue.

---

<div align="center">


## Enjoy Leaper Lab?

If you enjoy exploring Leaper Lab, consider giving this repository a ⭐.

I'd love to see what you create!

[**Open Simulator**](https://celinayu2027.github.io/Leaper_Lab/#simulator) · [**Open Image Studio**](https://celinayu2027.github.io/Leaper_Lab/#image-studio) · [**Report an Issue**](https://github.com/celinayu2027/Leaper_Lab/issues)

Created by Celina Yu

</div>
