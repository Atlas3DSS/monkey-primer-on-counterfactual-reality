#!/usr/bin/env python3
"""Deterministic zero-dependency verifier for A Monkey Primer on Counterfactual Reality."""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

FORBIDDEN_MD_PATTERNS = [
    ("AI_ANTITHESIS_CLICHE", re.compile(r"\bThis isn['’]t\b[^.\n]{1,80}[—–-]\s*it['’]s\b", re.I)),
    ("AI_SIGNPOST_CLICHE", re.compile(r"\b(And here['’]s the kicker|Sounds obvious|The good part\s*[—–-])", re.I)),
    ("AI_HYPE_ADJECTIVE", re.compile(r"\b(rock-solid|game-changing|trivially|bulldoze)\b", re.I)),
    ("INTERNAL_AGENT_CHATTER", re.compile(r"\b(sb send|sb attest|job-122[0-9]|att-[0-9a-f]{8})\b")),
]

FORBIDDEN_PATH_PATTERNS = [
    ("LOCAL_HOME_LEAK", re.compile(r"(?<![A-Za-z0-9.-])/home/[a-zA-Z0-9._-]+")),
    ("LOCAL_USERS_LEAK", re.compile(r"(?<![A-Za-z0-9.-])/Users/[a-zA-Z0-9._-]+")),
    ("LOCAL_WIN_USERS_LEAK", re.compile(r"[A-Za-z]:\\Users\\[a-zA-Z0-9._-]+")),
]

# SHA-256[:16] lowercase hashes of internal host mount paths and sealed blind-vault
# identifiers (matching phd-crosstalk-*/scripts/verify_domain_repo.py; zero plaintext).
FORBIDDEN_TOKEN_SHA256_16 = frozenset(
    {
        "58d7ca86ea8e4c91",
        "7ec9ca65846d8f92",
        "c4455baea9727a20",
        "6761bca9dc5f3303",
        "c428c138655fe4c9",
        "65433676392413ba",
    }
)


def scan_tracked_leaks(text: str) -> list[str]:
    hits: list[str] = []
    for label, pat in FORBIDDEN_PATH_PATTERNS:
        m = pat.search(text)
        if m:
            hits.append(f"{label}:{m.group(0)!r}")
    seen: set[str] = set()
    for raw in re.findall(r"/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+|[A-Za-z0-9_-]{8,}", text):
        low = raw.lower()
        if low in seen:
            continue
        seen.add(low)
        h = hashlib.sha256(low.encode("utf-8")).hexdigest()[:16]
        if h in FORBIDDEN_TOKEN_SHA256_16:
            hits.append(f"BLIND_OR_PATH_SHA256:{h}")
    return hits

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.*)$", re.M)


def slugify_heading(title: str) -> str:
    s = title.strip().lower()
    s = re.sub(r"[`*_~]", "", s)
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    return s


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def tracked_files() -> list[pathlib.Path]:
    files = []
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT)
        if rel.parts[0] == ".git" or "__pycache__" in rel.parts:
            continue
        if rel.name == "SHA256SUMS.txt":
            continue
        files.append(p)
    return files


def write_sha256sums() -> pathlib.Path:
    out = ROOT / "SHA256SUMS.txt"
    lines = [f"{sha256_file(p)}  {p.relative_to(ROOT).as_posix()}" for p in tracked_files()]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def verify() -> int:
    errors: list[str] = []

    # 1. Manifest integrity
    manifest_path = ROOT / "primer_manifest.json"
    if not manifest_path.exists():
        errors.append("Missing primer_manifest.json")
        manifest = {}
    else:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("epistemic_contract", {}).get("certifies_zero_unknowns") is not False:
            errors.append("primer_manifest.json must set certifies_zero_unknowns=false")
        manifest_paths = [c["path"] for c in manifest.get("chapters", [])]
        disk_paths = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "docs").glob("*.md"))
        if sorted(manifest_paths) != disk_paths:
            errors.append(f"Manifest/docs mismatch: manifest={manifest_paths} vs disk={disk_paths}")

    # 2. Required top-level files
    for req in ("README.md", "LICENSE", "ACKNOWLEDGEMENTS.md", "SHA256SUMS.txt", ".gitignore"):
        if not (ROOT / req).exists():
            errors.append(f"Missing required file: {req}")

    # 3. Markdown links, anchors, and style/blind-seal lint
    md_files = [ROOT / "README.md", ROOT / "ACKNOWLEDGEMENTS.md"] + sorted((ROOT / "docs").glob("*.md"))
    heading_cache: dict[pathlib.Path, set[str]] = {}
    for md in md_files:
        if not md.exists():
            continue
        txt = md.read_text(encoding="utf-8")
        heading_cache[md.resolve()] = {slugify_heading(m.group(1)) for m in HEADING_RE.finditer(txt)}

    for md in md_files:
        if not md.exists():
            continue
        rel = md.relative_to(ROOT).as_posix()
        txt = md.read_text(encoding="utf-8")

        for label, pat in FORBIDDEN_MD_PATTERNS:
            m = pat.search(txt)
            if m:
                errors.append(f"{rel}: forbidden {label} matched {m.group(0)!r}")

        for m in LINK_RE.finditer(txt):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            path_part, _, anchor = target.partition("#")
            resolved = (md.parent / path_part).resolve() if path_part else md.resolve()
            if not resolved.exists():
                errors.append(f"{rel}: broken link target {target!r}")
                continue
            if anchor and resolved in heading_cache and anchor not in heading_cache[resolved]:
                errors.append(f"{rel}: broken anchor #{anchor} in {resolved.relative_to(ROOT).as_posix()}")

    # 3b. Scan ALL tracked files (including verifier scripts) for local path or blind-vault leaks
    for p in tracked_files():
        rel = p.relative_to(ROOT).as_posix()
        txt = p.read_text(encoding="utf-8")
        for hit in scan_tracked_leaks(txt):
            errors.append(f"{rel}: leak detected ({hit})")

    # 4. SHA256SUMS verification
    sums_path = ROOT / "SHA256SUMS.txt"
    if sums_path.exists():
        listed: dict[str, str] = {}
        for line in sums_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            digest, rel = line.split("  ", 1)
            listed[rel] = digest
        actual = {p.relative_to(ROOT).as_posix(): sha256_file(p) for p in tracked_files()}
        if set(listed.keys()) != set(actual.keys()):
            errors.append(
                f"SHA256SUMS file set mismatch: missing={sorted(set(actual) - set(listed))}, "
                f"extra={sorted(set(listed) - set(actual))}"
            )
        for rel, digest in actual.items():
            if listed.get(rel) != digest:
                errors.append(f"SHA256 mismatch for {rel}")

    # 5. Zero __pycache__
    pycaches = list(ROOT.rglob("__pycache__"))
    if pycaches:
        errors.append(f"Found __pycache__ directories: {pycaches}")

    if errors:
        print("PRIMER VERIFY: FAIL", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(
        f"PRIMER VERIFY: PASS (chapters={len(manifest.get('chapters', []))}, "
        f"md_files={len(md_files)}, sha256_verified={len(tracked_files())}, pycache=0)"
    )
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify A Monkey Primer on Counterfactual Reality.")
    ap.add_argument("--write-sums", action="store_true", help="Regenerate SHA256SUMS.txt before verifying.")
    args = ap.parse_args()
    if args.write_sums:
        write_sha256sums()
    return verify()


if __name__ == "__main__":
    raise SystemExit(main())
