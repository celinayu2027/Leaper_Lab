def build_simulation():
    return r'''
<style>

/* ==============================
   1. Website appearance
   ============================== */

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: #0c111b;
    color: #f0f4fb;
    font: 15px/1.45 system-ui, sans-serif;
    --line: #293448;
    --mute: #abbacf;
    --mint: #67e3c3;
}

button, input, select {
    font: inherit;
    color: inherit;
    min-width: 0;
}

button, select {
    border: 1px solid #38445a;
    background: #1b2637;
    padding: 8px 13px;
    border-radius: 8px;
    cursor: pointer;
    font-weight: 560;
    font-size: 14px;
}

button:hover, select:hover {
    border-color: var(--mint);
    background: #243447;
}

button:disabled, select:disabled {
    opacity: 0.45;
    cursor: default;
}

button.primary {
    background: var(--mint);
    color: #092921;
    border-color: transparent;
}

button.primary:hover {
    background: #a0f5db;
}

button.danger {
    color: #ff9891;
}

button:focus-visible,
input:focus-visible,
select:focus-visible {
    outline: 2px solid var(--mint);
}

header, main, footer {
    max-width: 1480px;
    margin: auto;
    padding: 0 3.3vw;
}

header, .flex, nav, .stagehead, .playbar {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

header {
    justify-content: space-between;
    padding-block: 19px;
}

h1 {
    font: bold 24px/1.1 system-ui;
    letter-spacing: -1px;
    margin: 0;
}

.muted, small, label, footer {
    color: var(--mute);
    font-size: 14px;
}

.lab {
    display: grid;
    grid-template-columns: minmax(0, 1fr) 355px;
    gap: 20px;
    align-items: start;
}

article, aside {
    border: 1px solid var(--line);
    border-radius: 16px;
    background: #131c2a;
    overflow: hidden;
}

.stagehead, .playbar {
    padding: 15px 19px;
}

.stagehead {
    justify-content: space-between;
}

h2 {
    font-size: 16px;
    margin: 0;
    font-weight: 640;
}

strong {
    font-weight: 600;
}

/* ==============================
   2. Board appearance
   ============================== */

#stage {
    background: #060a13;
    height: clamp(320px, 52vh, 690px);
    position: relative;
    border-block: 1px solid var(--line);
    display: grid;
    place-items: center;
    overflow: hidden;
}

canvas {
    position: absolute;
    display: block;
    touch-action: none;
    cursor: crosshair;
}

#welcome {
    position: relative;
    pointer-events: none;
    text-align: center;
    padding: 20px;
    max-width: 90%;
}

#welcome h2 {
    font-size: clamp(22px, 2.6vw, 39px);
    letter-spacing: -1px;
    line-height: 1.2;
}

#welcome p {
    margin: 10px auto;
    color: #b9c9db;
}

#welcome button {
    pointer-events: auto;
    margin-top: 9px;
}

#welcome b {
    color: var(--mint);
    font: 600 13px monospace;
    letter-spacing: 2px;
    display: block;
    margin-bottom: 15px;
}

.stagehead span, .num {
    font: 14px ui-monospace, monospace;
    color: var(--mint);
}

.playbar {
    border-bottom: 1px solid var(--line);
}

input[type=range] {
    flex: 1;
    min-width: 70px;
    accent-color: var(--mint);
}

#ties { min-width: 98px; }

/* ==============================
   3. Control panel
   ============================== */

aside section, .block {
    padding: 17px 19px;
}

aside section + section {
    border-top: 1px solid var(--line);
}

.row {
    display: flex;
    align-items: end;
    gap: 8px;
    margin: 11px 0 8px;
}

.row label, .row button {
    flex: 1;
}

.row button {
    white-space: nowrap;
}

input[type=number] {
    display: block;
    width: 100%;
    background: #0b1320;
    border: 1px solid #354158;
    border-radius: 7px;
    margin-top: 4px;
    padding: 8px;
}

.row input {
    font: 15px/20px monospace;
    color: #eff5ff;
}

label {
    display: block;
}

section small {
    display: block;
    margin-top: 7px;
    line-height: 1.5;
}

#count {
    max-width: 110px;
}

#hint {
    color: #90dfd0;
    margin-top: 6px;
}

#hint.error {
    color: #ffad93;
}

/* ==============================
   4. Statistics table
   ============================== */

i {
    display: inline-block;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    margin-right: 7px;
}

table {
    border-collapse: collapse;
    width: 100%;
    text-align: right;
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
    font-size: 14px;
}

td, th {
    padding: 9px 8px;
    border-bottom: 1px solid var(--line);
}

td:first-child, th:first-child {
    text-align: left;
}

th {
    color: var(--mute);
    font-weight: 500;
    position: sticky;
    top: 0;
    background: #131c2a;
}

tr[data-i] {
    cursor: pointer;
}

tr[data-i]:hover, .selected {
    background: #23384a;
}

.tablewrap {
    max-height: 240px;
    overflow: auto;
    margin-top: 9px;
}

.end {
    justify-content: space-between;
}

summary {
    cursor: pointer;
    color: var(--mint);
}

details {
    font-size: 14px;
    color: var(--mute);
}

details p {
    margin: 10px 0 0;
}

#note {
    font-size: 14px;
    line-height: 1.5;
    color: #b6c5da;
}

#plotWrap {
    min-width: 0;
}

/* ==============================
   5. Dialog appearance
   ============================== */

dialog {
    background: #131c2a;
    color: #ebf3ff;
    max-height: 78vh;
    width: min(580px, 86vw);
    border: 1px solid #39506c;
    border-radius: 16px;
    padding: 24px;
}

dialog::backdrop {
    background: #070c17bb;
}

dialog p {
    white-space: pre-wrap;
    overflow-wrap: anywhere;
    line-height: 1.6;
}

dialog h2 {
    font-size: 24px;
    color: var(--mint);
}

dialog form {
    position: sticky;
    bottom: 0;
    text-align: right;
}

body, main {
    padding: 0;
    max-width: 1480px;
    margin: auto;
}

main {
    display: block;
    border: 0;
    background: none;
}

header, main {
    padding-inline: 3vw;
}

main nav {
    margin-bottom: 14px;
}

/* ==============================
   6. Smaller screens
   ============================== */

@media(max-width: 950px) {

    .lab {
        grid-template-columns: minmax(0, 1fr) 305px;
        gap: 12px;
    }

    header, main, footer {
        padding-inline: 14px;
    }

    aside section, .block, .playbar, .stagehead {
        padding: 13px;
    }

    .row button {
        padding-inline: 8px;
    }
}

@media(max-width: 760px) {

    .lab {
        display: flex;
        flex-direction: column;
    }

    article, aside {
        width: 100%;
    }

    #stage {
        height: 39vh;
        min-height: 260px;
    }

    nav {
        gap: 5px;
    }

    nav button {
        padding: 7px 8px;
    }

    header {
        padding-block: 12px;
    }

    #progress {
        order: 4;
        flex-basis: 100%;
    }

    .playbar {
        gap: 7px;
    }

    .stagehead {
        gap: 5px;
    }

    #welcome {
        padding: 8px;
    }

    #welcome h2 {
        font-size: 25px;
    }
}

</style>


<!-- ==============================
     7. File buttons
     ============================== -->

<nav>

    <button id="open">Open JSON</button>

    <button id="save">Save JSON</button>

    <button id="png">PNG</button>

    <button id="csv">CSV</button>

    <input hidden type="file" id="file" accept=".json">

</nav>


<div class="lab">

<article id="plotWrap">

    <!-- Territory map -->

    <div class="stagehead">

        <h2>Territory map</h2>

        <span id="dimensions">No board yet</span>

        <button type="button" id="ties">Hide ties</button>

    </div>


    <!-- Simulation board -->

    <div id="stage">

        <canvas
            id="map"
            aria-label="Interactive generalized leaper board">
        </canvas>

        <div id="welcome">

            <b>VORONOI LAB</b>

            <h2>Start with a board</h2>

            <p>
                Choose your rows and columns,
                then place a seed.
            </p>

            <button class="primary" id="setup">
                Set board size
            </button>

        </div>

    </div>


    <!-- Animation controls -->

    <div class="playbar">

        <button id="play" class="primary">
            Play
        </button>

        <button id="step">
            Step
        </button>

        <button id="replay">
            Replay
        </button>

        <input
            id="progress"
            type="range"
            value="0"
            min="0"
            max="0"
            aria-label="BFS step">

        <span class="num" id="time">
            0 / 0
        </span>

        <select aria-label="Playback delay" id="delay">

            <option value="1000">1 s</option>
            <option value="500">500 ms</option>
            <option selected value="300">300 ms</option>
            <option value="150">150 ms</option>
            <option value="50">50 ms</option>

        </select>

    </div>


    <!-- Live statistics -->

    <div class="block">

        <div class="flex end">

            <h2>Live statistics</h2>

            <span id="hover" class="muted">
                Hover for distances
            </span>

        </div>

        <div class="tablewrap">

            <table>

                <thead>

                    <tr>
                        <th>Seed</th>
                        <th>(x, y)</th>
                        <th>(a, b)</th>
                        <th>Cells</th>
                        <th>Share</th>
                        <th>Distance</th>
                    </tr>

                </thead>

                <tbody id="stats"></tbody>

            </table>

        </div>

        <div class="flex" id="note"></div>

    </div>

</article>


<!-- ==============================
     8. Settings
     ============================== -->

<aside>

    <section>

        <h2>Board size</h2>

        <div class="row">

            <label>
                Rows · m
                <input type="number" min="1" id="rows">
            </label>

            <label>
                Columns · n
                <input type="number" min="1" id="cols">
            </label>

            <button id="apply" class="primary">
                Apply
            </button>

        </div>

        <small id="bounds">
            Coordinates start at 0 in the bottom-left corner.
            0 ≤ x &lt; n and 0 ≤ y &lt; m.
        </small>

    </section>


    <!-- Seed editor -->

    <section>

        <div class="flex end">

            <h2>Seed editor</h2>

            <span class="num" id="selected"></span>

        </div>

        <div class="row" id="coords"></div>

        <div class="row">

            <button id="add" class="primary">
                Add seed
            </button>

            <button id="edit">
                Update
            </button>

            <button id="del" class="danger">
                Delete
            </button>

        </div>

        <small>
            Click a cell to set x and y.
            With a and b filled in, a click adds the seed.
            Drag a ring to move it.
        </small>

        <div id="hint" role="status"></div>

    </section>


    <!-- Random seed generator -->

    <section>

        <h2>Random seeds</h2>

        <div class="row">

            <label>
                Count
                <input id="count" type="number" min="1">
            </label>

            <button id="random">
                Add random
            </button>

        </div>

        <small>
            Use the a and b above, or clear both
            to randomize moves.
            Occupied cells are skipped.
        </small>

    </section>


    <section>
        <div class="row" style="margin:0">
            <button id="clear" type="button">Clear seeds</button>
            <button id="reset" type="button" class="danger">Reset all</button>
        </div>
        <small>Clear seeds keeps the board size. Reset all returns to the start.</small>
    </section>

    <!-- Instructions -->

    <section>

        <details>

            <summary>How the map works</summary>

            <p>
                Each seed jumps by (±a, ±b) or (±b, ±a).
                The earliest arrival owns the cell.
                All searches can cross every territory.
            </p>

            <p>
                White means a tie.
                Hide ties to see the first tied seed's color.
                Counts stay separate.
                Black cells have not been reached.
                Distances always show final shortest paths.
            </p>

            <p>
                PNG saves the current colors.
                CSV contains the final distances,
                with −1 for unreachable cells.
                JSON stores your board and seeds.
            </p>

        </details>

    </section>

</aside>

</div>


<script>

'use strict';

// ==============================
// 9. Basic variables
// ==============================

const $ = id => document.getElementById(id);

const canvas = $('map');

const ctx = canvas.getContext('2d');

const fields = ['x', 'y', 'a', 'b'];


$('coords').innerHTML = fields.map(c =>

    '<label>' + c +

    '<input type="number" id="' + c +

    '" min="' + ('xy'.includes(c) ? 0 : 1) +

    '"></label>'

).join('');


let m = 0;
let n = 0;

let S = [];

let ds = [];

let best;
let owner;
let tied;

let t = 0;
let last = 0;

let sel = -1;
let drag = -1;

let timer = null;

let hover = -1;
let pending = 0;
let showTies = true;
const initialBounds = $('bounds').textContent;

let colors = [];

let cache = new Map();

const DARK = '#060a13';
const WHITE = '#ffffff';


// ==============================
// 10. Automatic color generation
// ==============================

function color(i) {

    const base = [

        '#48cdb9',
        '#ff7867',
        '#9582fa',
        '#ffbf50',
        '#56a8ff',
        '#f181c8'

    ];

    if (i < base.length) {

        return base[i];

    }

    const h = (i * 0.38196601125 % 1) * 6;

    return '#' + [5, 3, 1].map(v => {

        let k = (h + v) % 6;

        return Math.round(

            255 * 0.95 *

            (1 - 0.63 * Math.max(

                0,

                Math.min(k, 4 - k, 1)

            ))

        ).toString(16).padStart(2, '0');

    }).join('');

}


// ==============================
// 11. Input validation
// ==============================

function integer(v, name, low = 1, high = 2147483647) {

    if (

        (
            typeof v !== 'number' &&

            !(
                typeof v === 'string' &&
                /^\d+$/.test(v)
            )
        )

        || !Number.isInteger(+v)

        || +v < low

        || +v > high

    ) {

        throw Error(

            name +

            ' must be an integer from ' +

            low +

            ' to ' +

            high +

            '.'

        );

    }

    return +v;

}


function check(h, w, s) {

    h = integer(h, 'Rows');

    w = integer(w, 'Columns');


    if (!Array.isArray(s)) {

        throw Error('Missing seed list.');

    }


    if (h * w > 250000 || h * w * s.length > 8000000) {

        throw Error(

            'Reduce size: max 250,000 cells and ' +

            '8,000,000 cell-seed pairs.'

        );

    }


    return [

        h,

        w,

        s.map((row, i) => {

            if (!Array.isArray(row) || row.length !== 4) {

                throw Error(

                    'Each seed needs x, y, a and b.'

                );

            }

            let [x, y, a, b] = row;

            a = integer(a, 'a');

            return [

                integer(x, 'S' + (i + 1) + ' x', 0, w - 1),

                integer(y, 'S' + (i + 1) + ' y', 0, h - 1),

                a,

                integer(b, 'b', a + 1)

            ];

        })

    ];

}


// ==============================
// 12. Breadth-First Search
// ==============================

function bfs(h, w, s) {

    const key = [h, w, ...s].join(',');


    if (cache.has(key)) {

        return cache.get(key);

    }


    const [x, y, a, b] = s;

    const d = new Int32Array(h * w).fill(-1);

    const q = new Int32Array(h * w);


    const moves = [

        [a, b],

        [a, -b],

        [-a, b],

        [-a, -b],

        [b, a],

        [b, -a],

        [-b, a],

        [-b, -a]

    ];


    let size = 1;

    q[0] = y * w + x;

    d[q[0]] = 0;


    for (let j = 0; j < size; j++) {

        const p = q[j];

        const cx = p % w;

        const cy = Math.floor(p / w);


        for (const [dx, dy] of moves) {

            const u = cx + dx;

            const v = cy + dy;

            const r = v * w + u;


            if (

                u >= 0 &&

                u < w &&

                v >= 0 &&

                v < h &&

                d[r] === -1

            ) {

                d[r] = d[p] + 1;

                q[size++] = r;

            }

        }

    }


    if (cache.size >= 12) {

        cache.delete(cache.keys().next().value);

    }


    cache.set(key, d);

    return d;

}


// ==============================
// 13. Voronoi calculation
// ==============================

function solve(h, w, s) {

    let D = s.map(row => bfs(h, w, row));

    let B = new Int32Array(h * w).fill(-1);

    let O = new Int32Array(h * w).fill(-1);

    let T = new Uint8Array(h * w);


    D.forEach((d, i) => {

        for (let p = 0; p < d.length; p++) {

            if (d[p] < 0) {

                continue;

            }


            if (B[p] < 0 || d[p] < B[p]) {

                B[p] = d[p];

                O[p] = i;

                T[p] = 0;

            }

            else if (B[p] === d[p]) {

                T[p] = 1;

            }

        }

    });


    return [

        D,

        B,

        O,

        T,

        B.reduce((a, b) => Math.max(a, b), 0)

    ];

}


// ==============================
// 14. Error messages
// ==============================

function hint(msg, error = false) {

    $('hint').className = error ? 'error' : '';

    $('hint').textContent = msg;

}


function safe(fn) {

    return e => {

        try {

            fn(e);

        }

        catch (err) {

            hint('Invalid input. ' + err.message, true);

        }

    };

}


function ready() {

    if (!m) {

        throw Error('Apply a board size first.');

    }

}


// ==============================
// 15. Seed information
// ==============================

function inputs() {

    return fields.map(c => $(c).value);

}


function fill(row) {

    fields.forEach((c, i) => {

        $(c).value = row?.[i] ?? '';

    });

}


function focusSeed(i) {

    sel = i;

    fill(S[i]);

    $('selected').textContent =

        i < 0 ? 'New' : 'S' + (i + 1);


    $('del').disabled = i < 0;

    $('edit').disabled = i < 0;

}


// ==============================
// 16. Update board
// ==============================

function commit(h, w, s, i = -1) {

    const valid = check(h, w, s);

    pause();

    if (pending) cancelAnimationFrame(pending);
    pending = 0;
    [m, n, S] = valid;


    hover = -1;

    drag = -1;


    $('rows').value = m;

    $('cols').value = n;


    $('bounds').textContent =

        '0 ≤ x ≤ ' + (n - 1) +

        '   ·   0 ≤ y ≤ ' + (m - 1) +

        '   ·   1 ≤ a < b';


    $('dimensions').textContent =

        m + ' rows × ' + n + ' cols';


    $('welcome').hidden = true;


    colors = S.map((_, i) => color(i));


    focusSeed(i);

    hint('');

    compute();

}


function compute() {

    pending = 0;

    [ds, best, owner, tied, last] = solve(m, n, S);

    t = last;

    $('progress').max = last;

    paint();

}


// ==============================
// 17. Draw the board
// ==============================

const layer = document.createElement('canvas');


function draw() {

    let W = $('stage').clientWidth;

    let H = $('stage').clientHeight;

    let ratio = devicePixelRatio || 1;


    let unit = m ? Math.min(W / n, H / m) : 1;


    let w = m ? Math.max(1, n * unit) : W;

    let h = m ? Math.max(1, m * unit) : H;


    canvas.style.width = w + 'px';

    canvas.style.height = h + 'px';


    canvas.width = Math.round(w * ratio);

    canvas.height = Math.round(h * ratio);


    ctx.scale(ratio, ratio);


    // Welcome screen

    if (!m) {

        canvas.style.cursor = 'default';


        for (let y = 4; y < h; y += 9) {

            for (let x = 4; x < w; x += 9) {

                let X = x / w;

                let Y = y / h;


                let r = Math.hypot(

                    (X - 0.5) * 1.2,

                    Y - 0.5

                );


                const d = Math.min(

                    Math.hypot(X - 0.05, Y - 0.12),

                    Math.hypot(X - 0.92, Y - 0.91),

                    Math.hypot(X - 0.03, Y - 0.94),

                    Math.hypot(X - 0.96, Y - 0.03)

                );


                ctx.fillStyle =

                    X < 0.5

                    ? (Y < 0.52 ? '#4cdfbb' : '#9689ff')

                    : (Y < 0.42 ? '#ffad71' : '#678cff');


                ctx.globalAlpha =

                    Math.max(

                        0.035,

                        Math.min(0.8, (r - 0.32) * 2.1)

                    )

                    *

                    (Math.floor(d * 40) % 4 === 0 ? 1 : 0.35);


                ctx.fillRect(x, y, 4, 4);

            }

        }


        ctx.globalAlpha = 1;

        return;

    }


    canvas.style.cursor = 'crosshair';

    ctx.imageSmoothingEnabled = false;

    ctx.drawImage(layer, 0, 0, w, h);


    // Grid lines

    if (unit >= 12) {

        ctx.strokeStyle = '#9aa9c42a';

        ctx.lineWidth = 0.7;

        ctx.beginPath();


        for (let i = 0; i <= n; i++) {

            ctx.moveTo(i * unit, 0);

            ctx.lineTo(i * unit, h);

        }


        for (let j = 0; j <= m; j++) {

            ctx.moveTo(0, j * unit);

            ctx.lineTo(w, j * unit);

        }


        ctx.stroke();

    }


    // Seed markers

    S.forEach(([x, y], i) => {

        const u = (x + 0.5) * unit;

        const v = (m - y - 0.5) * unit;


        const r = Math.max(

            4,

            Math.min(unit * 0.44, 13)

        );


        ctx.beginPath();

        ctx.arc(u, v, r, 0, 2 * Math.PI);

        ctx.fillStyle = '#0d1524';

        ctx.fill();

        ctx.lineWidth = 2;

        ctx.strokeStyle = i === sel ? '#ffda68' : 'white';

        ctx.stroke();


        if (r >= 8) {

            ctx.fillStyle = 'white';

            ctx.font = 'bold 11px system-ui';

            ctx.textAlign = 'center';

            ctx.textBaseline = 'middle';

            ctx.fillText(i + 1, u, v, r * 1.6);

        }

    });

}


// ==============================
// 18. Inspect distances
// ==============================

function inspect() {

    $('hover').textContent =

        hover < 0

        ? 'Hover for distances'

        : '(' + hover % n + ', ' +

          Math.floor(hover / n) + ')';


    for (let i = 0; i < S.length; i++) {

        let v = ds[i][hover];


        $('d' + i).textContent =

            hover < 0 ? '–' : v < 0 ? '∞' : v;

    }

}


// ==============================
// 19. Coloring and statistics
// ==============================

function paint() {
    $('clear').disabled = S.length === 0;
    $('ties').textContent = showTies ? 'Hide ties' : 'Show ties';


    for (let key of ['png', 'csv', 'save']) {

        $(key).disabled = !m;

    }


    for (let key of ['play', 'step', 'replay', 'progress']) {

        $(key).disabled = !last;

    }


    $('play').textContent =

        timer !== null ? 'Pause' : 'Play';


    $('progress').value = t;

    $('time').textContent = t + ' / ' + last;


    if (!m) {

        draw();

        return;

    }


    let count = Array(S.length).fill(0);

    let ties = 0;

    let empty = 0;

    let show = showTies;


    layer.width = n;

    layer.height = m;


    const g = layer.getContext('2d');

    const im = g.createImageData(n, m);


    const rgb = [...colors, WHITE, DARK].map(

        s => [1, 3, 5].map(

            k => parseInt(s.slice(k, k + 2), 16)

        )

    );


    for (let p = 0; p < m * n; p++) {

        let i = owner[p];


        // Unreached cells

        if (i < 0 || best[p] > t) {

            empty++;

            i = S.length + 1;

        }


        // Tied cells

        else if (tied[p]) {

            ties++;

            if (show) {

                i = S.length;

            }

        }


        // Exclusive territory

        else {

            count[i]++;

        }


        let z = (

            (m - 1 - Math.floor(p / n)) * n +

            p % n

        ) * 4;


        im.data[z] = rgb[i][0];

        im.data[z + 1] = rgb[i][1];

        im.data[z + 2] = rgb[i][2];

        im.data[z + 3] = 255;

    }


    g.putImageData(im, 0, 0);

    draw();


    const pct = v =>

        (100 * v / (m * n)).toFixed(2) + '%';


    $('stats').innerHTML = S.map(

        ([x, y, a, b], i) =>

        '<tr data-i="' + i +

        '" class="' + (i === sel ? 'selected' : '') + '">' +

        '<td><i style="background:' + colors[i] +

        '"></i>S' + (i + 1) + '</td>' +

        '<td>' + x + ', ' + y + '</td>' +

        '<td>' + a + ', ' + b + '</td>' +

        '<td>' + count[i] + '</td>' +

        '<td>' + pct(count[i]) + '</td>' +

        '<td id="d' + i + '"></td>' +

        '</tr>'

    ).join('');


    $('note').textContent =

        'Ties  ' + ties +

        ' (' + pct(ties) + ')' +

        '     ·     ' +

        (t === last ? 'Unreachable' : 'Unreached') +

        '  ' + empty +

        ' (' + pct(empty) + ')';


    inspect();

}


// ==============================
// 20. Animation
// ==============================

function pause() {

    clearTimeout(timer);

    timer = null;

    $('play').textContent = 'Play';

}


function schedule() {

    timer = t < last

        ? setTimeout(() => {

            t++;

            schedule();

        }, +$('delay').value)

        : null;


    paint();

}


// Play and pause

$('play').onclick = () => {

    if (timer !== null) {

        pause();

    }

    else {

        if (t === last) {

            t = 0;

        }

        schedule();

    }

};


// Replay

$('replay').onclick = () => {

    pause();

    t = 0;

    schedule();

};


// Single step

$('step').onclick = () => {

    pause();

    t = t === last ? 0 : t + 1;

    paint();

};


// Progress slider

$('progress').oninput = e => {

    pause();

    t = +e.target.value;

    paint();

};


// Show or hide ties

$('ties').onclick = () => {
    showTies = !showTies;
    paint();
};

$('clear').onclick = () => {
    if (!S.length || !confirm('Remove all seeds and keep the board size?')) return;
    cache.clear();
    commit(m, n, []);
};

$('reset').onclick = () => {
    if (!confirm('Reset the board, seeds and settings?')) return;
    pause();
    if (pending) cancelAnimationFrame(pending);
    pending = m = n = t = last = 0;
    hover = drag = -1;
    S = [];
    ds = [];
    colors = [];
    best = owner = tied = undefined;
    cache.clear();
    layer.width = layer.height = 0;
    showTies = true;
    focusSeed(-1);
    for (const id of ['rows','cols','count','file']) $(id).value = '';
    $('delay').value = '300';
    $('progress').max = 0;
    $('dimensions').textContent = 'No board yet';
    $('bounds').textContent = initialBounds;
    $('stats').replaceChildren();
    $('note').textContent = '';
    $('hover').textContent = 'Hover for distances';
    $('welcome').hidden = false;
    hint('');
    paint();
};


// ==============================
// 21. Board settings
// ==============================

$('setup').onclick = () => {

    $('rows').scrollIntoView({

        block: 'center'

    });

    $('rows').focus();

};


$('apply').onclick = safe(() => {

    commit(

        $('rows').value,

        $('cols').value,

        S,

        sel

    );

});


// ==============================
// 22. Add a seed
// ==============================

function add() {

    ready();

    let s = check(m, n, [inputs()])[2][0];


    if (

        S.some(r =>

            r[0] === s[0] &&

            r[1] === s[1]

        )

        &&

        !confirm('Another seed is here. Add both?')

    ) {

        return;

    }


    commit(m, n, [...S, s], S.length);

}


$('add').onclick = safe(add);


// ==============================
// 23. Update a seed
// ==============================

$('edit').onclick = safe(() => {

    commit(

        m,

        n,

        S.map((r, i) =>

            i === sel ? inputs() : r

        ),

        sel

    );

});


// ==============================
// 24. Delete a seed
// ==============================

$('del').onclick = safe(() => {

    commit(

        m,

        n,

        S.filter((_, i) => i !== sel)

    );

});


// Select a seed from statistics

$('stats').onclick = e => {

    let row = e.target.closest('tr');


    if (row) {

        focusSeed(+row.dataset.i);

        hint('');

        paint();

    }

};


// ==============================
// 25. Random seed generator
// ==============================

$('random').onclick = safe(() => {

    ready();


    let taken = new Set(

        S.map(([x, y]) => y * n + x)

    );


    let pool = [];


    for (let p = 0; p < n * m; p++) {

        if (!taken.has(p)) {

            pool.push(p);

        }

    }


    if (!pool.length) {

        throw Error('No empty cells remain.');

    }


    let count = integer(

        $('count').value,

        'Count',

        1,

        pool.length

    );


    let s = S.slice();

    let a = $('a').value;

    let b = $('b').value;

    let fixed = !!(a || b);


    if (fixed) {

        a = integer(a, 'a');

        b = integer(b, 'b', a + 1);

    }


    if ((count + s.length) * m * n > 8000000) {

        throw Error(

            'Reduce the count or board size.'

        );

    }


    for (let i = 0; i < count; i++) {

        const j = Math.floor(

            Math.random() * pool.length

        );


        const p = pool[j];


        pool[j] = pool[pool.length - 1];

        pool.pop();


        if (!fixed) {

            let max = Math.max(

                2,

                Math.min(9, Math.max(m, n) - 1)

            );


            a = 1 + Math.floor(

                Math.random() * (max - 1)

            );


            b = a + 1 + Math.floor(

                Math.random() * (max - a)

            );

        }


        s.push([

            p % n,

            Math.floor(p / n),

            a,

            b

        ]);

    }


    commit(m, n, s);


    if (fixed) {

        $('a').value = a;

        $('b').value = b;

    }

});


// ==============================
// 26. Mouse coordinates
// ==============================

function pos(e) {

    let r = canvas.getBoundingClientRect();


    let x = Math.floor(

        n * (e.clientX - r.left) / r.width

    );


    let y = m - 1 - Math.floor(

        m * (e.clientY - r.top) / r.height

    );


    return (

        x >= 0 &&

        x < n &&

        y >= 0 &&

        y < m

    )

    ? y * n + x

    : -1;

}


// ==============================
// 27. Click to place a seed
// ==============================

canvas.onpointerdown = safe(e => {

    if (!m || !e.isPrimary) {

        return;

    }


    let p = pos(e);


    if (p < 0) {

        return;

    }


    let x = p % n;

    let y = Math.floor(p / n);


    let i = S.findIndex(

        r => r[0] === x && r[1] === y

    );


    if (i >= 0) {

        pause();

        focusSeed(i);

        drag = i;

        canvas.setPointerCapture(e.pointerId);

        paint();

    }

    else {

        let a = $('a').value;

        let b = $('b').value;


        focusSeed(-1);

        fill([x, y, a, b]);

        paint();


        if (a && b) {

            add();

        }

        else {

            hint('Enter a and b, then click Add seed.');

            $('a').focus();

        }

    }

});


// ==============================
// 28. Drag a seed
// ==============================

canvas.onpointermove = e => {

    if (!m) {

        return;

    }


    let p = pos(e);

    hover = p;


    if (drag >= 0 && p >= 0) {

        S[drag][0] = p % n;

        S[drag][1] = Math.floor(p / n);


        fill(S[drag]);


        if (!pending) {

            pending = requestAnimationFrame(compute);

        }

    }

    else {

        inspect();

    }

};


canvas.onpointerup = canvas.onpointercancel = () => {

    drag = -1;


    if (pending) {

        cancelAnimationFrame(pending);

        compute();

    }

};


canvas.onpointerleave = () => {

    hover = -1;


    if (m) {

        inspect();

    }

};


// ==============================
// 29. Download function
// ==============================

function download(name, blob) {

    let a = document.createElement('a');


    a.href = URL.createObjectURL(blob);

    a.download = 'LeaperLab.' + name;


    document.body.appendChild(a);

    a.click();

    a.remove();


    setTimeout(() => {

        URL.revokeObjectURL(a.href);

    }, 30000);

}


// ==============================
// 30. Open JSON
// ==============================

$('open').onclick = () => {

    $('file').click();

};


$('file').onchange = async e => {

    let f = e.target.files[0];


    if (!f) {

        return;

    }


    try {

        let data = JSON.parse(await f.text());


        commit(

            data.rows,

            data.cols,

            data.seeds

        );

    }

    catch (err) {

        hint('Invalid file. ' + err.message, true);

    }

    finally {

        e.target.value = '';

    }

};


// ==============================
// 31. Save JSON
// ==============================

$('save').onclick = () => {

    download(

        'json',

        new Blob(

            [

                JSON.stringify({

                    rows: m,

                    cols: n,

                    seeds: S

                })

            ],

            {

                type: 'application/json'

            }

        )

    );

};


// ==============================
// 32. Export CSV
// ==============================

$('csv').onclick = () => {

    let lines = [

        [

            'x',

            'y',

            'owner',

            'min_distance',

            ...S.map((s, i) => 'S' + (i + 1))

        ].join(',')

    ];


    for (let p = 0; p < m * n; p++) {

        lines.push(

            [

                p % n,

                Math.floor(p / n),

                owner[p] < 0

                    ? 'unreachable'

                    : tied[p]

                    ? 'tie'

                    : 'S' + (owner[p] + 1),

                best[p],

                ...ds.map(d => d[p])

            ].join(',')

        );

    }


    download(

        'csv',

        new Blob(

            [

                '\uFEFF',

                lines.join('\r\n')

            ],

            {

                type: 'text/csv;charset=utf-8'

            }

        )

    );

};


// ==============================
// 33. Export PNG
// ==============================

$('png').onclick = safe(() => {

    pause();


    if (Math.max(n, m) > 32767) {

        throw Error(

            'This board is too long for a browser PNG.'

        );

    }


    let c = document.createElement('canvas');


    let z = Math.max(

        1,

        Math.floor(4096 / Math.max(n, m))

    );


    c.width = z * n;

    c.height = z * m;


    let g = c.getContext('2d');


    g.imageSmoothingEnabled = false;


    g.drawImage(

        layer,

        0,

        0,

        c.width,

        c.height

    );


    c.toBlob(b => {

        if (b) {

            download('png', b);

        }

        else {

            hint('Image too large for this browser.', true);

        }

    });

});


// ==============================
// 34. Start simulation
// ==============================

focusSeed(-1);

paint();

new ResizeObserver(draw).observe($('stage'));

</script>
'''
