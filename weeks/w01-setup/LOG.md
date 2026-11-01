# W1 log

A dated, running record of what was done this week, what was decided and why, and what broke.
Newest entries at the bottom. The capture headings in [README.md](README.md) are the distilled
version; this is the raw trail.

## 2026-10-24 to 2026-10-25 · Early build (backfilled from git)

**Done**
- Repo scaffold, uv environment, and free-tier LLM client.
- `raw.py` and `build.py`: seven functions passing, then the loops vs NumPy benchmark.
- README answers and capture headings; W1 post drafted and set to schedule for 2026-10-26.

**Decisions**
- Built the raw pass before the official Nov 2 start, ahead of the videos.

## 2026-11-01 · Prep review and study material

**Done**
- Audited W1 prep. Passing: `uv sync --locked`, `ruff check`, both notebooks running headless, all
  seven `raw.py` functions, and live `chat` calls to Gemini and Groq plus an `embed` call.
- Added `STUDY.md` (retest, chapter prompts, Crash Course plan, AI landscape, experiments) and
  `raw_part2.py` (span, 3D, rank, null space).
- Checked `raw_part2.py` as untouched stubs and with throwaway reference solutions kept outside
  the repo. Solutions aren't committed.

**Decisions**
- **`raw_part2.py` has no checks table.** The repo rule is that I write evaluation code, so
  `my_checks` is a stub, with notes on what's worth checking.
- **Landscape section sticks to stable structure.** The current-state snapshot is a research task
  with dated sources, since anything written in advance would go stale.
- **Benchmark rerun is left as a prediction exercise.** The audit ran the larger sizes, but the
  numbers stay out of the repo so that I can guess first.

**Problems**
- Not yet done: all Learn items, the `marimo tutorial`, Kaggle and Hugging Face accounts, Quarto.
- `raw.py` coverage gap: nothing exercises span (ch. 2), 3D (ch. 5), or rank and null space (ch. 7).
  `raw_part2.py` closes it.
- `matmul`, `matvec`, and `dot` accept mismatched shapes and return a wrong answer instead of
  raising an error. The checks don't catch this. Left to fix: STUDY.md §5.
- `inverse2` tests `det == 0`, which misses `[[0.1, 0.7], [0.3, 2.1]]`: singular on paper, but
  det comes out around 2.8e-17, so it returns a huge inverse instead of None. Left to fix: STUDY.md §5.
- `ruff format` would reflow the hand-aligned matrices in `raw.py`. Not run, since it's a
  readability call to make before the next commit.
- `posts/w01-big-o-vs-my-laptop.md` still shows `status: scheduled` with no `posted` date or URL,
  though its date has passed. It also says 500 to 740×, while the README says 500–750× and its
  table tops out at 702×.

**Next**
- Monday, Nov 2: retest, then chapters 1–4.
