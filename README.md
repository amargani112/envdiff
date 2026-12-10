# envdiff

A tiny, dependency-free CLI that compares your `.env.example` with your real `.env` and tells you which keys are missing, extra or blank. Handy as a pre-commit hook or CI step.

## Install

```bash
pip install .
```

## Usage

```bash
envdiff .env.example            # checks ./.env
envdiff .env.example .env.prod  # checks a specific file
envdiff .env.example --allow-extra --allow-empty
```

Exit codes: `0` ok, `1` differences found, `2` file not found.

Example output:

```
Missing in target:
  - DATABASE_URL
Not in reference:
  + DEBUG_TOKEN
```

## Use as a library

```python
from envdiff import load_env, compare

diff = compare(load_env(".env.example"), load_env(".env"))
print(diff.missing, diff.extra, diff.empty)
```

## Development

```bash
pip install pytest
pytest
```

## Contributing

Issues and pull requests are welcome. Ideas: `.env` variable type checks, multiline values, a GitHub Action wrapper.

## License

MIT
