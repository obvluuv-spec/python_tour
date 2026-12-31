# Python Tour

Python rewrite of my [Bash Tour](https://github.com/obvluuv-spec/bash_tour), a small collection of scripts I wrote while learning Bash. I'm rewriting them one by one to learn Python and compare both approaches.

## Scripts

| Bash          | Python        | Status  |
|---------------|---------------|---------|
| `cr_file.sh`  | `cr_file.py`  | done    |
| `push_all.sh` | `push_all.py` | planned |

- **cr_file:** creates empty files from the filenames passed as arguments. Existing files keep their content.
- **push_all:** stages all changes, commits them with a given message and pushes, asking for confirmation first.

## Usage

```bash
python3 cr_file.py notes.txt todo.txt
```

Requires Python 3.6+ and `touch` (Linux/macOS).
