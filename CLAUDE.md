When working with Marp slide decks (.md files containing `marp: true`), use the `marp-tools` CLI to manipulate slides instead of editing the markdown directly.

The tool is installed in the project venv at `.venv/bin/marp-tools`.

## Usage

```
.venv/bin/marp-tools <file> <command> [args]
```

### Commands

| Command | Description |
|---------|-------------|
| `number` | Add `<!-- slide N -->` comments to all slides |
| `update` | Fix / re-number existing slide comments |
| `get <N>` | Print content of slide N (1-based) |
| `remove <N>` | Remove slide N and renumber remaining |
| `add <N> --content '...'` | Add slide(s) after slide N (0 = beginning) |
| `add <N> --content-file <path>` | Add slides from a file |
| `count` | Print total number of slides |

### Workflow

1. **Always number first**: Run `number` or `update` to ensure all slides have `<!-- slide N -->` markers
2. **Use `get` to read**: Retrieve individual slides by number without loading the entire file
3. **Use `remove`/`add` to edit**: Structural changes automatically renumber all slides
4. **Multiple slides**: The `add` command supports `---` separators in `--content` to insert multiple slides at once
