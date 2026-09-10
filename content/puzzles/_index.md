+++
title = "Puzzles"
date = "2026-07-01"
draft = false
hideMeta = true
disableAnchoredHeadings = true
layout = "single"
aliases = ["/categories/puzzles/"]
+++

{{< rawhtml >}}
<style>
.puzzle-hub {
    --puzzle-ink: #666;
    --puzzle-muted: #666;
    --puzzle-line: #d8d8d8;
    color: var(--puzzle-ink);
}

.puzzle-hub-intro {
    color: var(--puzzle-muted);
    line-height: 1.65;
    max-width: 760px;
}

.puzzle-hub-grid {
    display: grid;
    gap: 16px;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    margin-top: 28px;
}

.puzzle-hub-card {
    border: 1px solid var(--puzzle-line);
    border-radius: 8px;
    color: inherit;
    display: grid;
    gap: 12px;
    min-height: 210px;
    padding: 18px;
    text-decoration: none;
    transition: border-color 0.16s ease, box-shadow 0.16s ease, transform 0.16s ease;
}

.puzzle-hub-card:hover {
    border-color: var(--puzzle-ink);
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08);
    transform: translateY(-1px);
}

.puzzle-hub-card strong {
    font-size: 1.25rem;
}

.puzzle-hub-card span,
.puzzle-hub-card p {
    color: var(--puzzle-muted);
    line-height: 1.55;
    margin: 0;
}

.puzzle-hub-card small {
    align-self: end;
    color: var(--puzzle-ink);
    font-weight: 700;
}
</style>

<section class="puzzle-hub">
    <p class="puzzle-hub-intro">A small puzzle corner with weekly problems and a generated Sudoku Station.</p>
    <div class="puzzle-hub-grid">
        <a class="puzzle-hub-card" href="/puzzles/weekly/">
            <strong>Weekly Puzzle</strong>
            <small>Open weekly puzzle</small>
        </a>
        <a class="puzzle-hub-card" href="/puzzles/sudoku-station/">
            <strong>Sudoku Station</strong>
            <small>Open Sudoku Station</small>
        </a>
    </div>
</section>
{{< /rawhtml >}}
