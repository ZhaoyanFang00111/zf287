+++
title = "Sudoku Station"
date = "2026-07-01"
draft = false
hideMeta = false
disableAnchoredHeadings = true
+++

{{< rawhtml >}}
<style>
.sudoku-station {
    --station-ink: #171717;
    --station-muted: #666;
    --station-line: #d8d8d8;
    --station-soft: #f6f6f2;
    --station-blue: #1f6fb2;
    --station-red: #b8322b;
    --station-green: #197850;
    color: var(--station-ink);
}

.station-top,
.problem-header,
.rule-panel {
    display: grid;
    gap: 12px;
}

.station-kicker,
.variant-name span,
.variant-rule,
.problem-note,
.problem-meta,
.station-status {
    color: var(--station-muted);
    font-size: 0.9rem;
    line-height: 1.55;
}

.station-actions,
.problem-actions,
.cell-pad {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
}

.station-button,
.pad-button {
    border: 1px solid var(--station-ink);
    border-radius: 6px;
    background: var(--station-ink);
    color: #fff;
    cursor: pointer;
    font: inherit;
    font-weight: 700;
    line-height: 1;
    padding: 11px 14px;
}

.station-button.secondary,
.pad-button {
    background: #fff;
    color: var(--station-ink);
}

.station-button:hover,
.pad-button:hover,
.variant-card:hover {
    transform: translateY(-1px);
}

.variant-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 14px;
    margin: 24px 0 30px;
}

.variant-card {
    min-height: 190px;
    border: 1px solid var(--station-line);
    border-radius: 8px;
    background: #fff;
    cursor: pointer;
    display: grid;
    grid-template-rows: auto 1fr auto;
    gap: 14px;
    padding: 16px;
    text-align: left;
    transition: transform 0.16s ease, border-color 0.16s ease, box-shadow 0.16s ease;
}

.variant-card[aria-pressed="true"] {
    border-color: var(--station-ink);
    box-shadow: 0 0 0 2px var(--station-ink);
}

.variant-name {
    display: grid;
    gap: 4px;
}

.variant-name strong {
    font-size: 1.08rem;
}

.variant-tag-row {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
}

.variant-tag {
    border: 1px solid var(--station-line);
    border-radius: 999px;
    color: #444;
    font-size: 0.78rem;
    padding: 4px 8px;
}

.problem-panel {
    border-top: 2px solid var(--station-ink);
    display: grid;
    gap: 20px;
    margin-top: 8px;
    padding-top: 24px;
}

.problem-title-row {
    align-items: start;
    display: flex;
    gap: 16px;
    justify-content: space-between;
}

.problem-title-row h2 {
    margin: 0;
}

.problem-stage {
    align-items: start;
    display: grid;
    grid-template-columns: minmax(280px, 680px) minmax(220px, 1fr);
    gap: 24px;
}

.board-box {
    background: #fff;
    display: grid;
    gap: 14px;
    max-width: 540px;
    width: 100%;
}

.sudoku-board {
    aspect-ratio: 1;
    border: 3px solid var(--station-ink);
    box-sizing: border-box;
    position: relative;
    width: 100%;
}

.sudoku-grid {
    display: grid;
    grid-template-columns: repeat(9, minmax(0, 1fr));
    grid-template-rows: repeat(9, minmax(0, 1fr));
    inset: 0;
    position: absolute;
}

.sudoku-cell {
    align-items: center;
    appearance: none;
    background: #fff;
    border: 0;
    border-bottom: 1px solid #777;
    border-radius: 0;
    border-right: 1px solid #777;
    color: var(--station-blue);
    box-sizing: border-box;
    display: flex;
    font: inherit;
    font-size: clamp(1rem, 6vw, 2rem);
    font-weight: 800;
    justify-content: center;
    min-width: 0;
    padding: 0;
    position: relative;
}

.sudoku-cell:nth-child(3n) {
    border-right-width: 2px;
    border-right-color: #111;
}

.sudoku-cell:nth-child(n + 19):nth-child(-n + 27),
.sudoku-cell:nth-child(n + 46):nth-child(-n + 54) {
    border-bottom-width: 2px;
    border-bottom-color: #111;
}

.sudoku-cell:nth-child(9n) {
    border-right: 0;
}

.sudoku-cell:nth-child(n + 73) {
    border-bottom: 0;
}

.sudoku-cell.is-given {
    color: var(--station-ink);
}

.sudoku-cell.is-editable {
    cursor: pointer;
}

.sudoku-cell.is-editable:hover,
.sudoku-cell.is-selected {
    background: #eef5ff;
    box-shadow: inset 0 0 0 2px var(--station-blue);
}

.sudoku-cell.is-wrong {
    background: #fff0ef;
    color: var(--station-red);
}

.sudoku-cell.is-cage {
    background: color-mix(in srgb, var(--cage-color, #f2f2f2) 22%, #fff);
    outline: 1px dashed rgba(0, 0, 0, 0.46);
    outline-offset: -4px;
}

.sudoku-cell.is-cage.is-selected {
    background: #eef5ff;
}

.cage-label {
    color: #333;
    font-size: 0.58rem;
    font-weight: 800;
    left: 5px;
    line-height: 1;
    position: absolute;
    top: 5px;
}

.mark-layer {
    inset: 0;
    pointer-events: none;
    position: absolute;
    z-index: 3;
}

.edge-mark {
    align-items: center;
    background: #fff;
    border: 1px solid #222;
    border-radius: 999px;
    display: flex;
    font-size: clamp(0.5rem, 1.8vw, 0.68rem);
    font-weight: 800;
    height: clamp(12px, 3.6%, 17px);
    justify-content: center;
    line-height: 1;
    pointer-events: none;
    position: absolute;
    width: clamp(12px, 3.6%, 17px);
    z-index: 2;
}

.edge-mark.diamond {
    border-radius: 2px;
    transform: rotate(45deg);
}

.edge-mark.diamond span {
    transform: rotate(-45deg);
}

.skyscraper-grid {
    aspect-ratio: 1;
    display: grid;
    grid-template-columns: 30px minmax(0, 1fr) 30px;
    grid-template-rows: 30px minmax(0, 1fr) 30px;
    max-width: 560px;
    width: 100%;
}

.skyscraper-board {
    aspect-ratio: auto;
    grid-column: 2;
    grid-row: 2;
    height: 100%;
    width: 100%;
}

.sky-clue {
    align-items: center;
    color: var(--station-blue);
    display: flex;
    font-weight: 800;
    justify-content: center;
}

.sky-clue.top,
.sky-clue.bottom {
    display: grid;
    grid-template-columns: repeat(9, minmax(0, 1fr));
}

.sky-clue.left,
.sky-clue.right {
    display: grid;
    grid-template-rows: repeat(9, minmax(0, 1fr));
}

.answer-sheet {
    display: grid;
    gap: 12px;
}

.answer-sheet .sudoku-board {
    border-width: 2px;
}

.rule-panel {
    background: var(--station-soft);
    border: 1px solid var(--station-line);
    border-radius: 8px;
    padding: 16px;
}

.rule-panel h3,
.rule-panel p {
    margin: 0;
}

.station-status {
    border-left: 3px solid var(--station-line);
    min-height: 1.55em;
    padding-left: 10px;
}

.station-status.is-good {
    border-left-color: var(--station-green);
    color: var(--station-green);
}

.station-status.is-bad {
    border-left-color: var(--station-red);
    color: var(--station-red);
}

.pad-button {
    min-width: 42px;
    padding: 10px 12px;
}

@media (max-width: 800px) {
    .problem-stage {
        grid-template-columns: 1fr;
    }

    .problem-title-row {
        display: grid;
    }
}

@media print {
    body {
        background: #fff;
    }

    .header,
    .footer,
    .station-top,
    .variant-grid,
    .problem-actions,
    .cell-pad {
        display: none !important;
    }

    .problem-panel {
        border-top: 0;
        padding-top: 0;
    }
}
</style>

<div class="sudoku-station" id="sudoku-station">
    <section class="station-top">
        <div class="station-kicker">Generated puzzles are checked for a unique solution before they are shown. Ordinary Sudokus come from QQWing; special variants use their own rule-aware generators.</div>
        <div class="station-actions">
            <button class="station-button" type="button" data-random-any>Random puzzle</button>
            <button class="station-button secondary" type="button" data-reset-station>Back to variants</button>
        </div>
    </section>

    <section class="variant-grid" aria-label="Sudoku variants" data-variant-grid></section>

    <section class="problem-panel" data-problem-panel hidden>
        <div class="problem-header">
            <div class="problem-title-row">
                <div>
                    <h2 data-problem-title></h2>
                    <div class="problem-meta" data-problem-meta></div>
                </div>
                <div class="problem-actions">
                    <button class="station-button" type="button" data-random-current>New random</button>
                    <button class="station-button secondary" type="button" data-check-puzzle>Check answer</button>
                    <button class="station-button secondary" type="button" data-print-puzzle>Print</button>
                </div>
            </div>
            <p class="problem-note" data-problem-note></p>
        </div>

        <div class="problem-stage">
            <div class="board-box" data-board-box></div>
            <aside class="rule-panel">
                <h3>Rule</h3>
                <p data-rule-text></p>
                <div class="cell-pad" data-cell-pad></div>
                <div class="station-status" data-status></div>
            </aside>
        </div>
    </section>
</div>

<script>
(function () {
    const rules = {
        standardEasy: "Standard 9x9 Sudoku: fill each row, column, and 3x3 box with the digits 1-9 without repeats. Easy puzzles keep more givens and usually move forward with basic singles.",
        standardMedium: "Standard 9x9 Sudoku: fill each row, column, and 3x3 box with the digits 1-9 without repeats. Medium puzzles remove more givens and require more scanning.",
        standardHard: "Standard 9x9 Sudoku: fill each row, column, and 3x3 box with the digits 1-9 without repeats. Hard puzzles leave more cells that cannot be solved by singles alone.",
        standardEvil: "Standard 9x9 Sudoku: fill each row, column, and 3x3 box with the digits 1-9 without repeats. Evil puzzles use fewer givens and resist basic singles for much longer.",
        jqk: "Based on standard 9x9 Sudoku. Whenever two orthogonally adjacent cells sum to 11, 12, or 13, the edge between them is marked J, Q, or K respectively.",
        killer: "The grid is divided into cages. The number in the upper-left of each cage is the sum of the digits in that cage; digits may not repeat within a cage. Standard Sudoku rules also apply.",
        one: "Based on standard Sudoku. If the ones digit of the sum, difference, or product of two orthogonally adjacent cells is 1, the edge between them is marked with an o.",
        prime: "Fill the grid with digits 1-9 so that each row, column, and 3x3 box has no repeats. If two adjacent cells form a two-digit prime when read left-to-right or top-to-bottom, their shared edge is marked with a diamond.",
        ruin: "An unfinished skyscraper Sudoku. Standard 9x9 Sudoku rules apply, and each outside clue gives the number of visible buildings from that direction. Taller buildings hide shorter buildings behind them."
    };

    const variants = [
        { id: "standardEasy", cn: "普通数独 Easy", en: "Standard Sudoku Easy", tags: ["ordinary", "easy"], mode: "generated", clueTarget: 40, minUnsolvedAfterSingles: 0, maxUnsolvedAfterSingles: 8, note: "A standard unique Sudoku with more givens and a singles-friendly path." },
        { id: "standardMedium", cn: "普通数独 Medium", en: "Standard Sudoku Medium", tags: ["ordinary", "medium"], mode: "generated", clueTarget: 34, minUnsolvedAfterSingles: 8, maxUnsolvedAfterSingles: 24, note: "A standard unique Sudoku with fewer givens and a little more resistance." },
        { id: "standardHard", cn: "普通数独 Hard", en: "Standard Sudoku Hard", tags: ["ordinary", "hard"], mode: "generated", clueTarget: 30, minUnsolvedAfterSingles: 22, maxUnsolvedAfterSingles: 48, note: "A standard unique Sudoku where naked singles do not carry most of the solve." },
        { id: "standardEvil", cn: "普通数独 Evil", en: "Standard Sudoku Evil", tags: ["ordinary", "evil"], mode: "generated", clueTarget: 26, minUnsolvedAfterSingles: 40, maxUnsolvedAfterSingles: 81, note: "A sparse standard unique Sudoku with a stricter difficulty filter." },
        { id: "jqk", cn: "JQK数独", en: "JQK Sudoku", tags: ["variant solver", "judge"], mode: "generated", clueTarget: 24, minUnsolvedAfterSingles: 14, requireVariantDependence: true, note: "J/Q/K marks and absent marks are both used by the solver." },
        { id: "killer", cn: "杀手数独", en: "Killer", tags: ["variant solver", "cages"], mode: "generated", clueTarget: 22, minUnsolvedAfterSingles: 14, requireVariantDependence: true, note: "Cage sums and no-repeat cage rules are used by the solver." },
        { id: "one", cn: "一元复始", en: "One-return Sudoku", tags: ["variant solver", "judge"], mode: "generated", clueTarget: 24, minUnsolvedAfterSingles: 14, requireVariantDependence: true, note: "The o marks and absent o marks are both used by the solver." },
        { id: "prime", cn: "质数数独", en: "Prime Sudoku", tags: ["variant solver", "judge"], mode: "generated", clueTarget: 24, minUnsolvedAfterSingles: 14, requireVariantDependence: true, note: "Prime diamonds and absent diamonds are both used by the solver." },
        { id: "ruin", cn: "废墟", en: "Ruin Skyscraper", tags: ["variant solver", "outside clues"], mode: "generated", clueTarget: 22, minUnsolvedAfterSingles: 10, requireVariantDependence: true, note: "Outside skyscraper clues are now part of the uniqueness check, so fewer inner givens are needed." }
    ].map((variant) => ({ ...variant, rule: rules[variant.id] }));

    const root = document.getElementById("sudoku-station");
    const variantGrid = root.querySelector("[data-variant-grid]");
    const panel = root.querySelector("[data-problem-panel]");
    const title = root.querySelector("[data-problem-title]");
    const meta = root.querySelector("[data-problem-meta]");
    const note = root.querySelector("[data-problem-note]");
    const ruleText = root.querySelector("[data-rule-text]");
    const boardBox = root.querySelector("[data-board-box]");
    const pad = root.querySelector("[data-cell-pad]");
    const statusBox = root.querySelector("[data-status]");

    let currentVariant = variants[0];
    let currentPuzzle = null;
    let selectedIndex = null;
    let renderToken = 0;

    const cageColors = ["#f7d35f", "#9ad6c8", "#eaa06d", "#a9c7f7", "#d7b6ef", "#a9d18e"];
    const regionColors = ["#f7d35f", "#9ad6c8", "#eaa06d", "#a9c7f7", "#d7b6ef", "#a9d18e", "#ef9a9a", "#80cbc4", "#b0bec5"];
    const ordinaryVariantIds = new Set(["standardEasy", "standardMedium", "standardHard", "standardEvil"]);
    let ordinaryPuzzlePool = null;
    const ordinaryPuzzlePoolPromise = loadOrdinaryPuzzlePool();
    const cageShape = [
        [[1, 1], [1, 2]], [[1, 3], [2, 3]], [[1, 4], [1, 5], [2, 4]], [[1, 6], [2, 6]], [[1, 7], [1, 8], [1, 9]],
        [[2, 1], [3, 1]], [[2, 2], [3, 2]], [[2, 5], [3, 5]], [[2, 7], [2, 8]], [[2, 9], [3, 9]],
        [[3, 3], [3, 4]], [[3, 6], [3, 7], [3, 8]], [[4, 1], [5, 1]], [[4, 2], [4, 3]], [[4, 4], [5, 4]],
        [[4, 5], [4, 6]], [[4, 7], [5, 7]], [[4, 8], [4, 9]], [[5, 2], [6, 2]], [[5, 3], [6, 3]],
        [[5, 5], [5, 6]], [[5, 8], [5, 9]], [[6, 1], [7, 1]], [[6, 4], [6, 5]], [[6, 6], [7, 6]],
        [[6, 7], [6, 8], [6, 9]], [[7, 2], [7, 3]], [[7, 4], [8, 4]], [[7, 5], [8, 5]], [[7, 7], [7, 8]],
        [[7, 9], [8, 9]], [[8, 1], [8, 2], [9, 1]], [[8, 3], [9, 3]], [[8, 6], [8, 7]], [[8, 8], [9, 8]],
        [[9, 2]], [[9, 4], [9, 5]], [[9, 6]], [[9, 7]], [[9, 9]]
    ];

    function createCards() {
        variantGrid.innerHTML = variants.map((variant) => `
            <button class="variant-card" type="button" data-variant-id="${variant.id}" aria-pressed="false">
                <span class="variant-name">
                    <strong>${variant.cn}</strong>
                    <span>${variant.en}</span>
                </span>
                <span class="variant-rule">${variant.rule}</span>
                <span class="variant-tag-row">
                    ${variant.tags.map((tag) => `<span class="variant-tag">${tag}</span>`).join("")}
                </span>
            </button>
        `).join("");
    }

    async function renderProblem(variant) {
        const token = ++renderToken;
        currentVariant = variant;
        selectedIndex = null;
        setStatus("Generating a unique puzzle...", "");
        title.textContent = `${variant.cn} random`;
        meta.textContent = `${variant.cn} / ${variant.en}`;
        note.textContent = variant.note;
        ruleText.textContent = variant.rule;
        boardBox.innerHTML = "";
        pad.innerHTML = "";

        const nextPuzzle = await createGeneratedPuzzle(variant);
        if (token !== renderToken) {
            return;
        }
        currentPuzzle = nextPuzzle;

        if (variant.id === "ruin") {
            boardBox.appendChild(renderSkyscraper(currentPuzzle));
            setStatus("Puzzle is unique with Sudoku plus skyscraper clues, but not as plain Sudoku.", "good");
        } else {
            boardBox.appendChild(createEntryBoard(currentPuzzle, { marks: currentPuzzle.marks, cages: currentPuzzle.cages }));
            const sourceLabel = currentPuzzle.source === "qqwing-pool" ? `QQWing ${currentPuzzle.difficulty || ""}`.trim() :
                variant.requireVariantDependence ? "Variant-dependent" : "Unique";
            const statusText = currentPuzzle.source === "qqwing-pool" ?
                `${sourceLabel} unique puzzle generated with ${currentPuzzle.clueCount} givens.` :
                `${sourceLabel} puzzle generated with ${currentPuzzle.clueCount} givens.`;
            setStatus(statusText, "good");
        }

        createPad(currentPuzzle.maxDigit);
        panel.hidden = false;
        variantGrid.querySelectorAll(".variant-card").forEach((card) => {
            card.setAttribute("aria-pressed", String(card.dataset.variantId === variant.id));
        });
    }

    async function createGeneratedPuzzle(variant) {
        if (ordinaryVariantIds.has(variant.id)) {
            const pooledPuzzle = await createPooledOrdinaryPuzzle(variant);
            if (pooledPuzzle) {
                return pooledPuzzle;
            }
        }

        const generated = generateUniqueSudoku(variant);
        const puzzle = {
            mode: "generated",
            maxDigit: 9,
            givens: generated.givens,
            solution: generated.solution,
            values: generated.givens.map((value) => value || ""),
            judgeable: true,
            clueCount: generated.givens.filter(Boolean).length
        };

        if (variant.id === "jqk" || variant.id === "one" || variant.id === "prime") {
            puzzle.marks = generated.edgeMarks;
        }
        if (variant.id === "killer") {
            puzzle.cages = generated.cages;
        }
        if (variant.id === "ruin") {
            puzzle.clues = generated.skyscraperClues;
        }

        return puzzle;
    }

    async function loadOrdinaryPuzzlePool() {
        try {
            const response = await fetch("/data/ordinary-sudokus.json", { cache: "no-store" });
            if (!response.ok) {
                return null;
            }
            ordinaryPuzzlePool = await response.json();
            return ordinaryPuzzlePool;
        } catch (error) {
            return null;
        }
    }

    async function createPooledOrdinaryPuzzle(variant) {
        const pool = ordinaryPuzzlePool || await ordinaryPuzzlePoolPromise;
        const choices = pool && pool.difficulties && pool.difficulties[variant.id];
        if (!Array.isArray(choices) || choices.length === 0) {
            return null;
        }
        const item = choices[Math.floor(Math.random() * choices.length)];
        return {
            mode: "generated",
            source: "qqwing-pool",
            maxDigit: 9,
            givens: item.givens,
            solution: item.solution,
            values: item.givens.map((value) => value || ""),
            judgeable: true,
            clueCount: item.clueCount || item.givens.filter(Boolean).length,
            difficulty: item.difficulty,
            stats: item.stats,
            unsolvedAfterSingles: item.unsolvedAfterSingles
        };
    }

    function createEntryBoard(puzzle, options) {
        const size = puzzle.size || 9;
        const board = document.createElement("div");
        board.className = "sudoku-board";
        const cellGrid = document.createElement("div");
        cellGrid.className = "sudoku-grid";
        cellGrid.style.gridTemplateColumns = `repeat(${size}, minmax(0, 1fr))`;
        cellGrid.style.gridTemplateRows = `repeat(${size}, minmax(0, 1fr))`;
        board.appendChild(cellGrid);
        if (size !== 9) {
            board.style.borderWidth = "2px";
        }

        const cageByCell = new Map();
        const cageLabelByCell = new Map();
        if (options && options.cages) {
            options.cages.forEach((cage, index) => {
                cageLabelByCell.set(cage.cells[0].join("-"), cage.sum);
                cage.cells.forEach((cell) => cageByCell.set(cell.join("-"), cageColors[index % cageColors.length]));
            });
        }

        for (let index = 0; index < puzzle.givens.length; index += 1) {
            const row = Math.floor(index / size) + 1;
            const column = index % size + 1;
            const value = puzzle.givens[index];
            const cell = document.createElement(value ? "div" : "button");
            cell.className = `sudoku-cell ${value ? "is-given" : "is-editable"}`;
            cell.dataset.index = String(index);
            cell.dataset.entryCell = "true";
            if (!value) {
                cell.type = "button";
                cell.addEventListener("click", () => selectCell(index));
            }
            if (size !== 9) {
                cell.style.borderRightWidth = column === size ? "0" : "1px";
                cell.style.borderBottomWidth = row === size ? "0" : "1px";
            }
            if (cageByCell.has(`${row}-${column}`)) {
                cell.classList.add("is-cage");
                cell.style.setProperty("--cage-color", cageByCell.get(`${row}-${column}`));
            }
            if (cageLabelByCell.has(`${row}-${column}`)) {
                const label = document.createElement("span");
                label.className = "cage-label";
                label.textContent = cageLabelByCell.get(`${row}-${column}`);
                cell.appendChild(label);
            }
            const number = document.createElement("span");
            number.dataset.cellValue = "true";
            number.textContent = value ? String(value) : "";
            cell.appendChild(number);
            cellGrid.appendChild(cell);
        }

        if (options && options.marks) {
            const markLayer = document.createElement("div");
            markLayer.className = "mark-layer";
            options.marks.forEach((mark) => {
                const marker = document.createElement("span");
                marker.className = `edge-mark ${mark.label === "◇" ? "diamond" : ""}`;
                marker.style.left = mark.dir === "h" ? `${mark.c / 9 * 100}%` : `${(mark.c - 0.5) / 9 * 100}%`;
                marker.style.top = mark.dir === "v" ? `${mark.r / 9 * 100}%` : `${(mark.r - 0.5) / 9 * 100}%`;
                marker.style.translate = "-50% -50%";
                marker.innerHTML = `<span>${mark.label}</span>`;
                markLayer.appendChild(marker);
            });
            board.appendChild(markLayer);
        }

        return board;
    }

    function renderSkyscraper(puzzle) {
        const wrap = document.createElement("div");
        wrap.className = "skyscraper-grid";
        const board = createEntryBoard(puzzle);
        board.classList.add("skyscraper-board");
        wrap.appendChild(board);

        [
            ["top", puzzle.clues.top, { gridColumn: 2, gridRow: 1 }],
            ["bottom", puzzle.clues.bottom, { gridColumn: 2, gridRow: 3 }],
            ["left", puzzle.clues.left, { gridColumn: 1, gridRow: 2 }],
            ["right", puzzle.clues.right, { gridColumn: 3, gridRow: 2 }]
        ].forEach(([side, values, position]) => {
            const strip = document.createElement("div");
            strip.className = `sky-clue ${side}`;
            strip.style.gridColumn = position.gridColumn;
            strip.style.gridRow = position.gridRow;
            values.forEach((value) => {
                const clue = document.createElement("span");
                clue.textContent = value;
                strip.appendChild(clue);
            });
            wrap.appendChild(strip);
        });

        return wrap;
    }

    function createPad(maxDigit) {
        pad.innerHTML = "";
        for (let digit = 1; digit <= maxDigit; digit += 1) {
            const button = document.createElement("button");
            button.className = "pad-button";
            button.type = "button";
            button.textContent = digit;
            button.addEventListener("click", () => enterDigit(String(digit)));
            pad.appendChild(button);
        }
        const clear = document.createElement("button");
        clear.className = "pad-button";
        clear.type = "button";
        clear.textContent = "Clear";
        clear.addEventListener("click", () => enterDigit(""));
        pad.appendChild(clear);

        const clearAll = document.createElement("button");
        clearAll.className = "pad-button";
        clearAll.type = "button";
        clearAll.textContent = "Clear all";
        clearAll.addEventListener("click", clearCurrentPuzzle);
        pad.appendChild(clearAll);
    }

    function selectCell(index) {
        selectedIndex = index;
        boardBox.querySelectorAll("[data-entry-cell]").forEach((cell) => {
            cell.classList.toggle("is-selected", cell.dataset.index === String(index));
        });
    }

    function enterDigit(value) {
        if (!currentPuzzle || selectedIndex === null || currentPuzzle.givens[selectedIndex]) {
            return;
        }
        currentPuzzle.values[selectedIndex] = value;
        const cell = boardBox.querySelector(`[data-index="${selectedIndex}"]`);
        if (cell) {
            cell.classList.remove("is-wrong");
            cell.classList.toggle("has-value", value !== "");
            cell.querySelector("[data-cell-value]").textContent = value;
        }
    }

    function clearCurrentPuzzle() {
        if (!currentPuzzle) {
            return;
        }
        currentPuzzle.values = currentPuzzle.givens.map((value) => value ? String(value) : "");
        selectedIndex = null;
        boardBox.querySelectorAll("[data-entry-cell]").forEach((cell) => {
            const index = Number(cell.dataset.index);
            const value = currentPuzzle.givens[index];
            cell.classList.remove("has-value", "is-selected", "is-wrong");
            if (!value) {
                const number = cell.querySelector("[data-cell-value]");
                if (number) {
                    number.textContent = "";
                }
            }
        });
        setStatus("All entered cells cleared.", "");
    }

    function checkCurrentPuzzle() {
        if (!currentPuzzle) {
            return;
        }
        boardBox.querySelectorAll("[data-entry-cell]").forEach((cell) => cell.classList.remove("is-wrong"));

        const blanks = currentPuzzle.values.filter((value) => value === "").length;
        if (blanks > 0) {
            setStatus(`${blanks} cells are still empty.`, "");
            return;
        }

        if (!currentPuzzle.judgeable) {
            setStatus("All entry cells are filled. Automatic correctness checking still needs a hand-authored solution/geometry map.", "good");
            return;
        }

        let wrong = 0;
        currentPuzzle.values.forEach((value, index) => {
            if (Number(value) !== currentPuzzle.solution[index]) {
                wrong += 1;
                const cell = boardBox.querySelector(`[data-index="${index}"]`);
                if (cell) {
                    cell.classList.add("is-wrong");
                }
            }
        });

        setStatus(wrong === 0 ? "Solved correctly." : `${wrong} cells are not correct yet.`, wrong === 0 ? "good" : "bad");
    }

    function setStatus(text, tone) {
        statusBox.textContent = text;
        statusBox.classList.toggle("is-good", tone === "good");
        statusBox.classList.toggle("is-bad", tone === "bad");
    }

    function generateUniqueSudoku(variant) {
        for (let attempt = 0; attempt < 80; attempt += 1) {
            const solutionGrid = generateSolutionGrid();
            const solution = solutionGrid.flat();
            const solverOptions = createVariantSolverOptions(variant, solution);
            if (variant.id === "ruin") {
                solverOptions.skyscraperClues = createSkyscraperClues(solution);
            }
            const givens = solution.slice();
            let clueCount = 81;

            shuffled([...Array(81).keys()]).forEach((index) => {
                if (clueCount <= variant.clueTarget) {
                    return;
                }
                const oldValue = givens[index];
                givens[index] = 0;
                if (countSolutions(givens, 2, solverOptions) !== 1) {
                    givens[index] = oldValue;
                } else {
                    clueCount -= 1;
                }
            });

            const unsolvedAfterSingles = countUnsolvedAfterSingles(givens);
            const minUnsolved = variant.minUnsolvedAfterSingles ?? 0;
            const maxUnsolved = variant.maxUnsolvedAfterSingles ?? 81;
            if (
                countSolutions(givens, 2, solverOptions) === 1 &&
                (!variant.requireVariantDependence || countSolutions(givens, 2) > 1) &&
                unsolvedAfterSingles >= minUnsolved &&
                unsolvedAfterSingles <= maxUnsolved
            ) {
                return {
                    givens,
                    solution,
                    cages: solverOptions.cages,
                    edgeMarks: solverOptions.edgeMarks,
                    skyscraperClues: solverOptions.skyscraperClues
                };
            }
        }
        throw new Error("Could not generate a unique Sudoku puzzle.");
    }

    function generateSolutionGrid() {
        const pattern = (row, column) => (row * 3 + Math.floor(row / 3) + column) % 9;
        const bands = shuffled([0, 1, 2]);
        const stacks = shuffled([0, 1, 2]);
        const rows = bands.flatMap((band) => shuffled([0, 1, 2]).map((row) => band * 3 + row));
        const columns = stacks.flatMap((stack) => shuffled([0, 1, 2]).map((column) => stack * 3 + column));
        const digits = shuffled([1, 2, 3, 4, 5, 6, 7, 8, 9]);
        return rows.map((row) => columns.map((column) => digits[pattern(row, column)]));
    }

    function countSolutions(input, limit, options = {}) {
        const board = input.slice();
        const rowMask = Array(9).fill(0);
        const colMask = Array(9).fill(0);
        const boxMask = Array(9).fill(0);
        const fullMask = 0x1ff;

        for (let index = 0; index < 81; index += 1) {
            const value = board[index];
            if (!value) {
                continue;
            }
            const bit = 1 << (value - 1);
            const row = Math.floor(index / 9);
            const column = index % 9;
            const box = Math.floor(row / 3) * 3 + Math.floor(column / 3);
            if ((rowMask[row] & bit) || (colMask[column] & bit) || (boxMask[box] & bit)) {
                return 0;
            }
            rowMask[row] |= bit;
            colMask[column] |= bit;
            boxMask[box] |= bit;
        }

        if (!variantConstraintsFit(board, options, -1, false)) {
            return 0;
        }

        function dfs(count) {
            if (count >= limit) {
                return count;
            }
            let bestIndex = -1;
            let bestMask = 0;
            let bestSize = 10;

            for (let index = 0; index < 81; index += 1) {
                if (board[index]) {
                    continue;
                }
                const row = Math.floor(index / 9);
                const column = index % 9;
                const box = Math.floor(row / 3) * 3 + Math.floor(column / 3);
                const mask = fullMask & ~(rowMask[row] | colMask[column] | boxMask[box]);
                const size = bitCount(mask);
                if (size === 0) {
                    return count;
                }
                if (size < bestSize) {
                    bestSize = size;
                    bestMask = mask;
                    bestIndex = index;
                    if (size === 1) {
                        break;
                    }
                }
            }

            if (bestIndex === -1) {
                if (!variantConstraintsFit(board, options, -1, true)) {
                    return count;
                }
                return count + 1;
            }

            const row = Math.floor(bestIndex / 9);
            const column = bestIndex % 9;
            const box = Math.floor(row / 3) * 3 + Math.floor(column / 3);
            let mask = bestMask;
            while (mask) {
                const bit = mask & -mask;
                const value = Math.log2(bit) + 1;
                board[bestIndex] = value;
                rowMask[row] |= bit;
                colMask[column] |= bit;
                boxMask[box] |= bit;
                if (variantConstraintsFit(board, options, bestIndex, false)) {
                    count = dfs(count);
                }
                rowMask[row] ^= bit;
                colMask[column] ^= bit;
                boxMask[box] ^= bit;
                board[bestIndex] = 0;
                if (count >= limit) {
                    return count;
                }
                mask -= bit;
            }
            return count;
        }

        return dfs(0);
    }

    function createVariantSolverOptions(variant, solution) {
        if (variant.id === "jqk") {
            const edgeMarks = createJqkMarks(solution);
            return { edgeMarks, edgeType: "jqk", edgeMap: createEdgeMap(edgeMarks) };
        }
        if (variant.id === "one") {
            const edgeMarks = createOneMarks(solution);
            return { edgeMarks, edgeType: "one", edgeMap: createEdgeMap(edgeMarks) };
        }
        if (variant.id === "prime") {
            const edgeMarks = createPrimeMarks(solution);
            return { edgeMarks, edgeType: "prime", edgeMap: createEdgeMap(edgeMarks) };
        }
        if (variant.id === "killer") {
            const cages = createKillerCages(solution);
            return { cages, cellToCage: createCellToCage(cages) };
        }
        return {};
    }

    function variantConstraintsFit(board, options, changedIndex, complete) {
        if (options.edgeMap && !edgeConstraintsFit(board, options, changedIndex, complete)) {
            return false;
        }
        if (options.cages && !killerConstraintsFit(board, options, changedIndex, complete)) {
            return false;
        }
        if (options.skyscraperClues) {
            if (complete) {
                return skyscraperCluesMatch(board, options.skyscraperClues);
            }
            if (changedIndex < 0) {
                return allCompletedSkyscraperLinesStillFit(board, options.skyscraperClues);
            }
            const row = Math.floor(changedIndex / 9);
            const column = changedIndex % 9;
            if (!completedSkyscraperLinesStillFit(board, options.skyscraperClues, row, column)) {
                return false;
            }
        }
        return true;
    }

    function createEdgeMap(marks) {
        const map = new Map();
        marks.forEach((mark) => {
            const start = (mark.r - 1) * 9 + (mark.c - 1);
            const end = mark.dir === "h" ? start + 1 : start + 9;
            map.set(`${start}-${end}`, mark.label);
        });
        return map;
    }

    function edgeConstraintsFit(board, options, changedIndex, complete) {
        const indices = complete || changedIndex < 0 ? [...Array(81).keys()] : [changedIndex];
        for (const index of indices) {
            const row = Math.floor(index / 9);
            const column = index % 9;
            const value = board[index];
            if (!value) {
                continue;
            }
            const neighbors = [];
            if (column < 8) neighbors.push([index, index + 1, "h"]);
            if (column > 0) neighbors.push([index - 1, index, "h"]);
            if (row < 8) neighbors.push([index, index + 9, "v"]);
            if (row > 0) neighbors.push([index - 9, index, "v"]);

            for (const [start, end, dir] of neighbors) {
                const first = board[start];
                const second = board[end];
                if (!first || !second) {
                    continue;
                }
                const actual = markerLabelFor(options.edgeType, first, second, dir);
                const expected = options.edgeMap.get(`${start}-${end}`) || null;
                if (actual !== expected) {
                    return false;
                }
            }
        }
        return true;
    }

    function markerLabelFor(edgeType, first, second) {
        if (edgeType === "jqk") {
            return { 11: "J", 12: "Q", 13: "K" }[first + second] || null;
        }
        if (edgeType === "one") {
            return (first + second) % 10 === 1 || Math.abs(first - second) % 10 === 1 || (first * second) % 10 === 1 ? "o" : null;
        }
        if (edgeType === "prime") {
            return isPrime(first * 10 + second) ? "◇" : null;
        }
        return null;
    }

    function createCellToCage(cages) {
        const map = new Map();
        cages.forEach((cage, index) => {
            cage.cells.forEach((cell) => {
                map.set((cell[0] - 1) * 9 + (cell[1] - 1), index);
            });
        });
        return map;
    }

    function killerConstraintsFit(board, options, changedIndex, complete) {
        const cageIndexes = complete || changedIndex < 0 ? options.cages.map((_, index) => index) : [options.cellToCage.get(changedIndex)];
        for (const cageIndex of cageIndexes) {
            if (cageIndex === undefined) {
                continue;
            }
            const cage = options.cages[cageIndex];
            const seen = new Set();
            let sum = 0;
            let filled = 0;
            for (const cell of cage.cells) {
                const value = board[(cell[0] - 1) * 9 + (cell[1] - 1)];
                if (!value) {
                    continue;
                }
                if (seen.has(value)) {
                    return false;
                }
                seen.add(value);
                sum += value;
                filled += 1;
            }
            if (sum > cage.sum) {
                return false;
            }
            if ((complete || filled === cage.cells.length) && sum !== cage.sum) {
                return false;
            }
        }
        return true;
    }

    function countUnsolvedAfterSingles(input) {
        const board = input.slice();
        let progress = true;
        while (progress) {
            progress = false;
            for (let index = 0; index < 81; index += 1) {
                if (board[index]) {
                    continue;
                }
                const candidates = candidatesFor(board, index);
                if (candidates.length === 1) {
                    board[index] = candidates[0];
                    progress = true;
                }
            }
        }
        return board.filter((value) => !value).length;
    }

    function candidatesFor(board, index) {
        const used = new Set();
        const row = Math.floor(index / 9);
        const column = index % 9;
        for (let c = 0; c < 9; c += 1) {
            used.add(board[row * 9 + c]);
        }
        for (let r = 0; r < 9; r += 1) {
            used.add(board[r * 9 + column]);
        }
        const boxRow = Math.floor(row / 3) * 3;
        const boxColumn = Math.floor(column / 3) * 3;
        for (let r = boxRow; r < boxRow + 3; r += 1) {
            for (let c = boxColumn; c < boxColumn + 3; c += 1) {
                used.add(board[r * 9 + c]);
            }
        }
        return [1, 2, 3, 4, 5, 6, 7, 8, 9].filter((value) => !used.has(value));
    }

    function bitCount(mask) {
        let count = 0;
        while (mask) {
            mask &= mask - 1;
            count += 1;
        }
        return count;
    }

    function createKillerCages(solution) {
        return cageShape.map((cells, index) => ({
            cells,
            color: cageColors[index % cageColors.length],
            sum: cells.reduce((total, cell) => total + solution[(cell[0] - 1) * 9 + (cell[1] - 1)], 0)
        }));
    }

    function edgeMarks(solution, predicate, labeler) {
        const marks = [];
        for (let row = 0; row < 9; row += 1) {
            for (let column = 0; column < 9; column += 1) {
                const current = solution[row * 9 + column];
                if (column < 8) {
                    const right = solution[row * 9 + column + 1];
                    if (predicate(current, right, "h")) {
                        marks.push({ r: row + 1, c: column + 1, dir: "h", label: labeler(current, right) });
                    }
                }
                if (row < 8) {
                    const down = solution[(row + 1) * 9 + column];
                    if (predicate(current, down, "v")) {
                        marks.push({ r: row + 1, c: column + 1, dir: "v", label: labeler(current, down) });
                    }
                }
            }
        }
        return marks;
    }

    function createJqkMarks(solution) {
        return edgeMarks(solution, (a, b) => [11, 12, 13].includes(a + b), (a, b) => ({ 11: "J", 12: "Q", 13: "K" }[a + b]));
    }

    function createOneMarks(solution) {
        return edgeMarks(solution, (a, b) => (a + b) % 10 === 1 || Math.abs(a - b) % 10 === 1 || (a * b) % 10 === 1, () => "o");
    }

    function createPrimeMarks(solution) {
        return edgeMarks(solution, (a, b) => isPrime(a * 10 + b), () => "◇");
    }

    function createSkyscraperClues(solution) {
        const rows = Array.from({ length: 9 }, (_, row) => solution.slice(row * 9, row * 9 + 9));
        const columns = Array.from({ length: 9 }, (_, column) => rows.map((row) => row[column]));
        return {
            top: columns.map(visibleCount),
            bottom: columns.map((column) => visibleCount([...column].reverse())),
            left: rows.map(visibleCount),
            right: rows.map((row) => visibleCount([...row].reverse()))
        };
    }

    function skyscraperCluesMatch(board, clues) {
        const rows = Array.from({ length: 9 }, (_, row) => board.slice(row * 9, row * 9 + 9));
        const columns = Array.from({ length: 9 }, (_, column) => rows.map((row) => row[column]));
        return rows.every((row, index) => visibleCount(row) === clues.left[index] && visibleCount([...row].reverse()) === clues.right[index]) &&
            columns.every((column, index) => visibleCount(column) === clues.top[index] && visibleCount([...column].reverse()) === clues.bottom[index]);
    }

    function completedSkyscraperLinesStillFit(board, clues, row, column) {
        const rowValues = board.slice(row * 9, row * 9 + 9);
        if (rowValues.every(Boolean)) {
            if (visibleCount(rowValues) !== clues.left[row] || visibleCount([...rowValues].reverse()) !== clues.right[row]) {
                return false;
            }
        }
        const columnValues = Array.from({ length: 9 }, (_, index) => board[index * 9 + column]);
        if (columnValues.every(Boolean)) {
            if (visibleCount(columnValues) !== clues.top[column] || visibleCount([...columnValues].reverse()) !== clues.bottom[column]) {
                return false;
            }
        }
        return true;
    }

    function allCompletedSkyscraperLinesStillFit(board, clues) {
        for (let row = 0; row < 9; row += 1) {
            const rowValues = board.slice(row * 9, row * 9 + 9);
            if (rowValues.every(Boolean) && (visibleCount(rowValues) !== clues.left[row] || visibleCount([...rowValues].reverse()) !== clues.right[row])) {
                return false;
            }
        }
        for (let column = 0; column < 9; column += 1) {
            const columnValues = Array.from({ length: 9 }, (_, index) => board[index * 9 + column]);
            if (columnValues.every(Boolean) && (visibleCount(columnValues) !== clues.top[column] || visibleCount([...columnValues].reverse()) !== clues.bottom[column])) {
                return false;
            }
        }
        return true;
    }

    function visibleCount(values) {
        let peak = 0;
        let count = 0;
        values.forEach((value) => {
            if (value > peak) {
                peak = value;
                count += 1;
            }
        });
        return count;
    }

    function isPrime(value) {
        if (value < 2) {
            return false;
        }
        for (let divisor = 2; divisor * divisor <= value; divisor += 1) {
            if (value % divisor === 0) {
                return false;
            }
        }
        return true;
    }

    function shuffled(items) {
        const result = items.slice();
        for (let index = result.length - 1; index > 0; index -= 1) {
            const swapIndex = Math.floor(Math.random() * (index + 1));
            [result[index], result[swapIndex]] = [result[swapIndex], result[index]];
        }
        return result;
    }

    createCards();
    async function showVariant(variant, shouldScroll) {
        await renderProblem(variant);
        if (shouldScroll && !panel.hidden) {
            panel.scrollIntoView({ behavior: "smooth", block: "start" });
        }
    }

    variantGrid.addEventListener("click", (event) => {
        const card = event.target.closest("[data-variant-id]");
        if (!card) {
            return;
        }
        const variant = variants.find((item) => item.id === card.dataset.variantId);
        showVariant(variant, true);
    });

    root.querySelector("[data-random-any]").addEventListener("click", () => {
        showVariant(variants[Math.floor(Math.random() * variants.length)], true);
    });
    root.querySelector("[data-random-current]").addEventListener("click", () => {
        showVariant(currentVariant, false);
    });
    root.querySelector("[data-check-puzzle]").addEventListener("click", checkCurrentPuzzle);
    root.querySelector("[data-print-puzzle]").addEventListener("click", () => window.print());
    root.querySelector("[data-reset-station]").addEventListener("click", () => {
        panel.hidden = true;
        selectedIndex = null;
        variantGrid.querySelectorAll(".variant-card").forEach((card) => card.setAttribute("aria-pressed", "false"));
    });

    document.addEventListener("keydown", (event) => {
        if (!currentPuzzle || selectedIndex === null) {
            return;
        }
        if (/^[1-9]$/.test(event.key) && Number(event.key) <= currentPuzzle.maxDigit) {
            enterDigit(event.key);
        }
        if (event.key === "Backspace" || event.key === "Delete" || event.key === "0") {
            enterDigit("");
        }
    });
})();
</script>
{{< /rawhtml >}}
