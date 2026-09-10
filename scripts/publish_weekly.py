#!/usr/bin/env python3
"""Guided publisher for the site's weekly puzzle."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import socket
import subprocess
import sys
import unicodedata
import webbrowser
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "weekly_puzzles.json"
IMAGE_DIR = ROOT / "static" / "images" / "puzzles" / "weekly"
DEPLOY_TARGET = "zf287@files.srcf.net:public_html/"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a weekly puzzle, preview it, and optionally publish it."
    )
    parser.add_argument("--title", help="Puzzle title")
    parser.add_argument("--date", dest="puzzle_date", help="Week date in YYYY-MM-DD format")
    parser.add_argument("--statement-file", type=Path, help="Read the statement from a text file")
    parser.add_argument("--image", type=Path, help="Optional puzzle image")
    parser.add_argument("--image-alt", help="Accessible description of the image")
    parser.add_argument("--hint", help="Optional hint")
    parser.add_argument("--solution", help="Optional solution, shown after the puzzle is archived")
    parser.add_argument("--no-preview", action="store_true", help="Skip the browser preview")
    parser.add_argument("--publish", action="store_true", help="Publish to SRCF after building")
    return parser.parse_args()


def ask(prompt: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    value = input(f"{prompt}{suffix}: ").strip()
    return value or default


def ask_yes_no(prompt: str, default: bool = False) -> bool:
    marker = "Y/n" if default else "y/N"
    while True:
        value = input(f"{prompt} [{marker}]: ").strip().lower()
        if not value:
            return default
        if value in {"y", "yes"}:
            return True
        if value in {"n", "no"}:
            return False
        print("Please answer y or n.")


def ask_multiline(label: str, required: bool = False) -> str:
    print(f"\n{label}")
    print("Enter the text below. A line containing only a single . finishes it.")
    while True:
        lines: list[str] = []
        while True:
            try:
                line = input()
            except EOFError:
                line = "."
            if line == ".":
                break
            lines.append(line)
        value = "\n".join(lines).strip()
        if value or not required:
            return value
        print("The puzzle statement cannot be empty. Please try again.")


def validate_date(value: str) -> str:
    try:
        return date.fromisoformat(value).isoformat()
    except ValueError as error:
        raise ValueError("The date must use YYYY-MM-DD format.") from error


def display_date(value: str) -> str:
    parsed = date.fromisoformat(value)
    return f"{parsed.day} {parsed.strftime('%B %Y')}"


def slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-z0-9]+", "-", normalized.lower()).strip("-")
    return slug or "weekly-puzzle"


def load_data() -> dict:
    with DATA_FILE.open(encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data.get("puzzles"), list):
        raise ValueError(f"Invalid puzzle data in {DATA_FILE}")
    return data


def copy_image(source: Path, puzzle_id: str) -> tuple[str, Path]:
    source = source.expanduser().resolve()
    if not source.is_file():
        raise FileNotFoundError(f"Image not found: {source}")
    allowed = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
    suffix = source.suffix.lower()
    if suffix not in allowed:
        raise ValueError(f"Unsupported image type {suffix}. Use JPG, PNG, WebP, or GIF.")
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    destination = IMAGE_DIR / f"{puzzle_id}{suffix}"
    shutil.copy2(source, destination)
    return f"/images/puzzles/weekly/{destination.name}", destination


def save_data(data: dict) -> None:
    temporary = DATA_FILE.with_suffix(".json.tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    temporary.replace(DATA_FILE)


def run_build() -> None:
    print("\nChecking and building the site...")
    subprocess.run(["hugo", "--gc", "--minify"], cwd=ROOT, check=True)


def available_port(preferred: int = 1314) -> int:
    with socket.socket() as probe:
        try:
            probe.bind(("127.0.0.1", preferred))
            return preferred
        except OSError:
            probe.bind(("127.0.0.1", 0))
            return int(probe.getsockname()[1])


def preview() -> None:
    port = available_port()
    url = f"http://localhost:{port}/puzzles/weekly/"
    command = [
        "hugo",
        "server",
        "--bind",
        "127.0.0.1",
        "--port",
        str(port),
        "--disableFastRender",
    ]
    print(f"\nPreview: {url}")
    print("Press Enter here when you have finished checking it.")
    server = subprocess.Popen(command, cwd=ROOT, stdout=subprocess.DEVNULL)
    try:
        webbrowser.open(url)
        input()
    finally:
        server.terminate()
        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()
            server.wait()


def deploy() -> None:
    print("\nPublishing to SRCF. Your SSH login may ask for authentication.")
    subprocess.run(
        ["rsync", "-avz", "--delete", "public/", DEPLOY_TARGET],
        cwd=ROOT,
        check=True,
    )
    print("Published to https://zf287.user.srcf.net/puzzles/weekly/")


def main() -> int:
    args = parse_args()
    print("Weekly Puzzle Publisher")
    print("=======================")

    title = args.title or ask("Puzzle title")
    if not title:
        raise ValueError("The puzzle title cannot be empty.")
    puzzle_date = validate_date(args.puzzle_date or ask("Week date", date.today().isoformat()))

    if args.statement_file:
        statement = args.statement_file.expanduser().read_text(encoding="utf-8").strip()
        if not statement:
            raise ValueError("The statement file is empty.")
    else:
        statement = ask_multiline("Puzzle statement", required=True)

    image_source = args.image
    if image_source is None:
        image_value = ask("Optional image path (leave blank for none)")
        image_source = Path(image_value) if image_value else None

    image_alt = args.image_alt or ""
    if image_source and not image_alt:
        image_alt = ask("Short description of the image", title)

    hint = args.hint if args.hint is not None else ask_multiline("Optional hint")
    solution = args.solution if args.solution is not None else ask_multiline(
        "Optional solution (hidden until this puzzle enters the archive)"
    )

    puzzle_id = f"{puzzle_date}-{slugify(title)}"
    data = load_data()
    existing = next((item for item in data["puzzles"] if item["id"] == puzzle_id), None)
    if existing and not ask_yes_no("A puzzle with this date and title exists. Replace it?"):
        print("No changes made.")
        return 0

    image_url = existing.get("image", "") if existing else ""
    copied_image: Path | None = None
    if image_source:
        image_url, copied_image = copy_image(image_source, puzzle_id)

    puzzle = {
        "id": puzzle_id,
        "title": title,
        "date": puzzle_date,
        "displayDate": display_date(puzzle_date),
        "statement": statement,
        "image": image_url,
        "imageAlt": image_alt,
        "hint": hint,
        "solution": solution,
    }

    previous_data = DATA_FILE.read_bytes()
    data["puzzles"] = [item for item in data["puzzles"] if item["id"] != puzzle_id]
    data["puzzles"].append(puzzle)
    data["puzzles"].sort(key=lambda item: (item["date"], item["id"]), reverse=True)
    data["current"] = puzzle_id
    save_data(data)

    try:
        run_build()
    except (OSError, subprocess.CalledProcessError):
        DATA_FILE.write_bytes(previous_data)
        if copied_image:
            copied_image.unlink(missing_ok=True)
        print("The site did not build, so the puzzle data was restored.", file=sys.stderr)
        raise

    print(f"Saved '{title}'. The previous current puzzle is now in the archive.")

    if not args.no_preview:
        preview()

    should_publish = args.publish or ask_yes_no("Publish this version to SRCF now?")
    if should_publish:
        deploy()
    else:
        print("Saved locally. Run ./publish-weekly again when you are ready for the next puzzle.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (EOFError, KeyboardInterrupt):
        print("\nCancelled. No deployment was made.", file=sys.stderr)
        raise SystemExit(130)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Error: {error}", file=sys.stderr)
        raise SystemExit(1)
