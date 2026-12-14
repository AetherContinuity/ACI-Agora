"""Copy Actions artifacts of runs cited in research documents into data/runs/.

A claim that cites a run id must stay checkable after the artifact expires.
This script scans the repository's Markdown files for run ids, downloads the
artifacts of every cited run that is not yet archived, verifies each zip
against GitHub's digest, and extracts it to data/runs/<run_id>/<artifact>/.

Standard library only. Needs GITHUB_TOKEN (or GH_TOKEN) and GITHUB_REPOSITORY. Runs not found
there are looked up in PERSIST_EXTRA_REPOS (comma-separated).
"""
import hashlib
import io
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "runs"
RUN_ID = re.compile(r"\b4\d{10}\b")
API = "https://api.github.com"


class _StripAuthOnRedirect(urllib.request.HTTPRedirectHandler):
    """Artifact downloads redirect to signed storage URLs, which reject a token."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        new = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new is not None:
            new.remove_header("Authorization")
        return new


_opener = urllib.request.build_opener(_StripAuthOnRedirect)


def _get(url, token, raw=False):
    req = urllib.request.Request(url, headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    with _opener.open(req, timeout=120) as r:
        body = r.read()
    return body if raw else json.loads(body)


def cited_runs():
    ids = set()
    for p in ROOT.rglob("*.md"):
        if ".git" in p.parts or OUT in p.parents:
            continue
        ids.update(RUN_ID.findall(p.read_text(encoding="utf-8", errors="replace")))
    return sorted(ids)


def _safe_extract(data, dest):
    files = []
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        if z.testzip() is not None:
            raise ValueError("corrupt zip")
        for info in z.infolist():
            if info.is_dir():
                continue
            target = (dest / info.filename).resolve()
            if dest.resolve() not in target.parents:
                raise ValueError(f"unsafe path in zip: {info.filename}")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(z.read(info))
            files.append({
                "path": str(target.relative_to(dest)),
                "bytes": info.file_size,
                "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
            })
    return files


def archive_run(repos, run_id, token):
    """Look the run up in each repository in turn; the first match is archived."""
    for repo in repos:
        base = f"{API}/repos/{repo}/actions/runs/{run_id}"
        try:
            run = _get(base, token)
            break
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
    else:
        return {"run_id": int(run_id), "status": "not_found_in_repository", "searched": repos}
    arts = _get(f"{base}/artifacts?per_page=100", token)["artifacts"]
    record = {
        "run_id": run["id"],
        "repository": repo,
        "workflow": run["name"],
        "head_branch": run["head_branch"],
        "head_sha": run["head_sha"],
        "conclusion": run["conclusion"],
        "created_at": run["created_at"],
        "html_url": run["html_url"],
        "artifacts": [],
    }
    run_dir = OUT / str(run_id)
    for a in arts:
        entry = {"id": a["id"], "name": a["name"], "expired": a["expired"]}
        if not a["expired"]:
            data = _get(a["archive_download_url"], token, raw=True)
            digest = hashlib.sha256(data).hexdigest()
            if a.get("digest") and a["digest"] != f"sha256:{digest}":
                raise ValueError(f"digest mismatch for artifact {a['id']}")
            entry["zip_sha256"] = digest
            entry["files"] = _safe_extract(data, run_dir / a["name"])
        record["artifacts"].append(entry)
    record["status"] = "archived" if any("files" in x for x in record["artifacts"]) else "no_artifacts"
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "run.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    return {k: record[k] for k in ("run_id", "repository", "workflow", "status")}


def main():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY", "AetherContinuity/ACI-Agora")
    # Runs cited here were also made in other ACI repositories.
    extra = os.environ.get("PERSIST_EXTRA_REPOS", "AetherContinuity/aethercontinuity.github.io")
    repos = [repo] + [r.strip() for r in extra.split(",") if r.strip() and r.strip() != repo]
    if not token:
        sys.exit("GITHUB_TOKEN or GH_TOKEN required")
    OUT.mkdir(parents=True, exist_ok=True)
    index_path = OUT / "index.json"
    index = json.loads(index_path.read_text()) if index_path.exists() else {}
    failures = 0
    for run_id in cited_runs():
        if run_id in index and index[run_id]["status"] != "not_found_in_repository":
            continue
        try:
            index[run_id] = archive_run(repos, run_id, token)
        except Exception as e:  # keep archiving the rest; report at the end
            failures += 1
            print(run_id, "FAILED", e, file=sys.stderr)
            continue
        print(run_id, index[run_id]["status"])
        index_path.write_text(json.dumps(dict(sorted(index.items())), indent=2, ensure_ascii=False) + "\n")
    if failures:
        sys.exit(f"{failures} run(s) failed; archived runs are kept")


if __name__ == "__main__":
    main()
