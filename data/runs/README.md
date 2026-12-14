# data/runs — archived artifacts of cited runs

Every GitHub Actions run cited by id in this repository's Markdown is copied here, so the claim stays checkable after the artifact expires (GitHub's default retention is 90 days).

- `data/runs/<run_id>/run.json` — run metadata, artifact ids, zip SHA-256 (verified against GitHub's digest) and per-file SHA-256.
- `data/runs/<run_id>/<artifact_name>/` — the extracted artifact files.
- `data/runs/index.json` — one status line per cited run: `archived`, `no_artifacts` or `not_found_in_repository`.

Produced by `scripts/persist_runs.py`; `.github/workflows/persist-runs.yml` runs it daily and proposes new archives as a pull request on the `data-archive` branch.

Rule: a claim cites a file under `data/runs/`, not only a run id.
