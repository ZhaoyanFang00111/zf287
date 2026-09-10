#!/usr/bin/env python3
"""Generate ordinary Sudoku pools with the QQWing command line generator."""

from __future__ import annotations

import argparse
import csv
import json
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path


DIFFICULTIES = {
    "standardEasy": {"label": "easy", "qqwing": "simple"},
    "standardMedium": {"label": "medium", "qqwing": "easy"},
    "standardHard": {"label": "hard", "qqwing": "intermediate"},
    "standardEvil": {"label": "evil", "qqwing": "expert"},
}

STAT_FIELDS = [
    "Givens",
    "Singles",
    "Hidden Singles",
    "Naked Pairs",
    "Hidden Pairs",
    "Pointing Pairs/Triples",
    "Box/Line Intersections",
    "Guesses",
    "Backtracks",
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--per-difficulty", type=int, default=12)
    parser.add_argument("--output", default="static/data/ordinary-sudokus.json")
    parser.add_argument("--qqwing-jar", default="scripts/vendor/qqwing-1.3.4.jar")
    parser.add_argument("--qqwing-command", default="")
    parser.add_argument("--symmetry", default="random")
    parser.add_argument("--seed", default="", help="Accepted for compatibility; QQWing does not expose a seed option.")
    args = parser.parse_args()

    qqwing_command = resolve_qqwing_command(args.qqwing_command, args.qqwing_jar)
    output = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "source": "QQWing 1.3.4 command line generator",
        "difficultyMap": {variant_id: config["qqwing"] for variant_id, config in DIFFICULTIES.items()},
        "perDifficulty": args.per_difficulty,
        "symmetry": args.symmetry,
        "difficulties": {},
    }
    if args.seed:
        output["requestedSeed"] = args.seed

    for variant_id, config in DIFFICULTIES.items():
        rows = run_qqwing(qqwing_command, args.per_difficulty, config["qqwing"], args.symmetry)
        puzzles = []
        seen = set()
        for row in rows:
            givens = parse_grid(row["Puzzle"])
            solution = parse_grid(row["Solution"])
            key = "".join(str(value) for value in givens)
            if key in seen:
                continue
            seen.add(key)
            validate_puzzle(givens, solution)
            stats = {field: int(row[field]) for field in STAT_FIELDS}
            puzzles.append(
                {
                    "givens": givens,
                    "solution": solution,
                    "clueCount": stats["Givens"],
                    "difficulty": row["Difficulty"],
                    "stats": stats,
                }
            )

        if len(puzzles) != args.per_difficulty:
            raise RuntimeError(f"Expected {args.per_difficulty} {variant_id} puzzles, got {len(puzzles)}.")
        output["difficulties"][variant_id] = puzzles

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(output, separators=(",", ":")), encoding="utf-8")
    print(f"Wrote {output_path} with {args.per_difficulty} QQWing puzzles per difficulty.")


def resolve_qqwing_command(command: str, jar_path: str) -> list[str]:
    if command:
        return command.split()
    installed = shutil.which("qqwing")
    if installed:
        return [installed]
    jar = Path(jar_path)
    if jar.exists():
        return ["java", "-jar", str(jar)]
    raise FileNotFoundError(
        "QQWing was not found. Install a qqwing command or download scripts/vendor/qqwing-1.3.4.jar."
    )


def run_qqwing(command: list[str], count: int, difficulty: str, symmetry: str) -> list[dict[str, str]]:
    args = [
        *command,
        "--generate",
        str(count),
        "--difficulty",
        difficulty,
        "--symmetry",
        symmetry,
        "--solution",
        "--csv",
        "--stats",
    ]
    completed = subprocess.run(args, check=True, capture_output=True, text=True)
    return list(csv.DictReader(completed.stdout.splitlines()))


def parse_grid(value: str) -> list[int]:
    grid = [0 if char == "." else int(char) for char in value.strip()]
    if len(grid) != 81:
        raise ValueError(f"Expected an 81-character Sudoku grid, got {len(grid)} characters.")
    return grid


def validate_puzzle(givens: list[int], solution: list[int]) -> None:
    for given, solved in zip(givens, solution):
        if given and given != solved:
            raise ValueError("A given value does not match the QQWing solution.")
    if not is_complete_solution(solution):
        raise ValueError("QQWing returned an invalid solution grid.")
    if count_solutions(givens, 2) != 1:
        raise ValueError("QQWing puzzle failed the local uniqueness check.")


def is_complete_solution(board: list[int]) -> bool:
    groups = []
    groups.extend(board[row * 9 : row * 9 + 9] for row in range(9))
    groups.extend([board[row * 9 + column] for row in range(9)] for column in range(9))
    for box_row in range(0, 9, 3):
        for box_column in range(0, 9, 3):
            groups.append(
                [
                    board[row * 9 + column]
                    for row in range(box_row, box_row + 3)
                    for column in range(box_column, box_column + 3)
                ]
            )
    return all(sorted(group) == list(range(1, 10)) for group in groups)


def count_solutions(input_board: list[int], limit: int) -> int:
    board = input_board[:]
    row_mask = [0] * 9
    col_mask = [0] * 9
    box_mask = [0] * 9

    for index, value in enumerate(board):
        if not value:
            continue
        bit = 1 << (value - 1)
        row = index // 9
        column = index % 9
        box = (row // 3) * 3 + column // 3
        if row_mask[row] & bit or col_mask[column] & bit or box_mask[box] & bit:
            return 0
        row_mask[row] |= bit
        col_mask[column] |= bit
        box_mask[box] |= bit

    def dfs(count: int) -> int:
        if count >= limit:
            return count
        best_index = -1
        best_mask = 0
        best_size = 10

        for index, value in enumerate(board):
            if value:
                continue
            row = index // 9
            column = index % 9
            box = (row // 3) * 3 + column // 3
            mask = 0x1FF & ~(row_mask[row] | col_mask[column] | box_mask[box])
            size = mask.bit_count()
            if size == 0:
                return count
            if size < best_size:
                best_size = size
                best_mask = mask
                best_index = index
                if size == 1:
                    break

        if best_index < 0:
            return count + 1

        row = best_index // 9
        column = best_index % 9
        box = (row // 3) * 3 + column // 3
        mask = best_mask
        while mask:
            bit = mask & -mask
            value = bit.bit_length()
            board[best_index] = value
            row_mask[row] |= bit
            col_mask[column] |= bit
            box_mask[box] |= bit
            count = dfs(count)
            row_mask[row] ^= bit
            col_mask[column] ^= bit
            box_mask[box] ^= bit
            board[best_index] = 0
            if count >= limit:
                return count
            mask -= bit
        return count

    return dfs(0)


if __name__ == "__main__":
    main()
