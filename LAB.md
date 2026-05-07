# Lab 10: Matrix Builds in GitHub Actions

## Goal

Write a GitHub Actions workflow that tests the `pathutils` library across
**three Python versions** (3.10, 3.11, 3.12) and **two operating systems**
(Ubuntu and Windows) in a single workflow file.

By the end, your Actions tab will show **6 parallel jobs** — one for every
combination of OS and Python version — all triggered from a single `push`.

You will not write any Python code. The source and tests are already here.
Your deliverable is the workflow file.

---

## What you have

| File | What it does |
|---|---|
| `src/pathutils.py` | Three cross-platform path-handling helpers |
| `tests/test_pathutils.py` | 14 pytest tests covering all three functions |
| `requirements.txt` | Single test dependency: `pytest` |

Verify everything passes locally before touching the workflow:

```bash
pip install -r requirements.txt
pytest tests/ -v
```

---

## Acceptance criteria

The workflow you write must:

- [ ] Trigger on `push` (any branch) and on `pull_request`
- [ ] Define a `matrix` strategy with two dimensions:
  - `os`: `ubuntu-latest` and `windows-latest`
  - `python-version`: `"3.10"`, `"3.11"`, `"3.12"` (quoted strings)
- [ ] Set `runs-on: ${{ matrix.os }}` so each combination runs on its declared OS
- [ ] Use `actions/checkout@v4` to check out the code
- [ ] Use `actions/setup-python@v5` with `python-version: ${{ matrix.python-version }}`
- [ ] Install dependencies with `pip install -r requirements.txt`
- [ ] Run the test suite with `pytest tests/ -v`
- [ ] Produce exactly **6 passing jobs** visible in the Actions tab

---

## Hints

1. A `matrix` under `strategy:` takes key–value pairs where each value is a list.
   GitHub Actions generates one job per combination automatically — no loops needed.

2. The `python-version` values must be **quoted strings** in YAML (`"3.10"` not `3.10`).
   Without quotes, YAML parses `3.10` as the float `3.1`, which breaks `setup-python`.

3. Add `fail-fast: false` to your `strategy:` block. Without it, the first failing
   job cancels all remaining ones — useful in production, annoying while learning
   when you want to see all 6 results at once.

---

## Where the workflow goes

Create your workflow file at:

```
.github/workflows/matrix-ci.yml
```
