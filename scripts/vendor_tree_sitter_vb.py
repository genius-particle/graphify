"""Vendor tree-sitter-vb-dotnet generated C sources.

This script copies only parser-related files under src/ into this repo:
- src/parser.c
- src/scanner.c (optional)
- src/tree_sitter/parser.h
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path


REPO_OFFICIAL = "https://github.com/CodeAnt-AI/tree-sitter-vb-dotnet.git"
REPO_PROXY = "https://gh-proxy.org/https://github.com/CodeAnt-AI/tree-sitter-vb-dotnet.git"
# Verified via `git ls-remote` against CodeAnt-AI/tree-sitter-vb-dotnet on 2026-04-22.
DEFAULT_COMMIT = "cfca210ce8fdcb5245bd9cd5c47ce0a21a8488d5"


def _run(cmd: list[str], cwd: Path | None = None) -> None:
    subprocess.run(cmd, cwd=str(cwd) if cwd else None, check=True)


def _clone_repo(dest: Path, commit: str, repo: str | None = None) -> str:
    candidates = [repo] if repo else [REPO_OFFICIAL, REPO_PROXY]
    last_error: Exception | None = None

    for candidate in candidates:
        if not candidate:
            continue
        try:
            _run(["git", "clone", "--depth", "1", candidate, str(dest)])
            _run(["git", "fetch", "--depth", "1", "origin", commit], cwd=dest)
            _run(["git", "checkout", commit], cwd=dest)
            return candidate
        except Exception as exc:  # pragma: no cover - exercised by integration usage
            last_error = exc
            if dest.exists():
                shutil.rmtree(dest)
                dest.mkdir(parents=True, exist_ok=True)

    if last_error:
        raise RuntimeError("Failed to clone and checkout requested commit.") from last_error
    raise RuntimeError("No repository candidates available.")


def _copy_file(src: Path, dst: Path) -> bool:
    if not src.exists():
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Vendor tree-sitter-vb-dotnet parser sources.")
    parser.add_argument("--commit", default=DEFAULT_COMMIT, help="Commit hash to vendor from.")
    parser.add_argument("--repo", default=None, help="Override git clone URL.")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    vendor_src = root / "vendor" / "tree-sitter-vb-dotnet" / "src"
    vendor_tree_sitter = vendor_src / "tree_sitter"

    with tempfile.TemporaryDirectory(prefix="tree-sitter-vb-dotnet-") as tmpdir:
        tmp = Path(tmpdir) / "repo"
        tmp.mkdir(parents=True, exist_ok=True)
        used_repo = _clone_repo(tmp, args.commit, args.repo)

        copied = []
        if _copy_file(tmp / "src" / "parser.c", vendor_src / "parser.c"):
            copied.append("src/parser.c")
        if _copy_file(tmp / "src" / "scanner.c", vendor_src / "scanner.c"):
            copied.append("src/scanner.c")
        if _copy_file(tmp / "src" / "tree_sitter" / "parser.h", vendor_tree_sitter / "parser.h"):
            copied.append("src/tree_sitter/parser.h")

    if "src/parser.c" not in copied or "src/tree_sitter/parser.h" not in copied:
        raise RuntimeError("Required files missing: parser.c and/or tree_sitter/parser.h")

    print(f"Vendored from: {used_repo}")
    print(f"Commit: {args.commit}")
    print("Copied files:")
    for item in copied:
        print(f"- {item}")


if __name__ == "__main__":
    main()
