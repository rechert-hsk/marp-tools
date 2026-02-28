# marp-tools

CLI tool to manage large [Marp](https://marp.app/) slide decks from the command line. Designed to be used by AI agents (e.g. Claude Code) to surgically read and edit individual slides without processing the entire file.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Usage

```
marp-tools <file.md> <command> [arguments]
```

### Commands

#### `number` — Add slide markers

Adds `<!-- slide N -->` comments to every slide in the deck.

```bash
marp-tools slides.md number
```

#### `update` — Fix numbering

Re-numbers slides after manual edits that may have broken the sequence.

```bash
marp-tools slides.md update
```

#### `get <N>` — Extract a slide

Print the content of slide N (1-based).

```bash
marp-tools slides.md get 3
```

#### `remove <N>` — Delete a slide

Remove slide N and renumber the remaining slides.

```bash
marp-tools slides.md remove 5
```

#### `add <N> --content '...'` — Insert slides

Insert one or more slides after slide N. Use N=0 to insert at the beginning. Use `---` in the content to add multiple slides.

```bash
# Single slide
marp-tools slides.md add 2 --content '## New Slide\n\nContent here'

# From a file
marp-tools slides.md add 2 --content-file new_slides.md

# Multiple slides inline
marp-tools slides.md add 2 --content $'## Slide A\n\n---\n\n## Slide B'
```

#### `count` — Count slides

```bash
marp-tools slides.md count
```

## Claude Code Integration

This project includes a `CLAUDE.md` and `.claude/settings.json` that teach Claude Code how to use `marp-tools`. When you open this project in Claude Code, it will automatically use the CLI to manipulate Marp slide decks.

## Development

```bash
source .venv/bin/activate
pip install pytest
pytest tests/ -v
```

## License

MIT
