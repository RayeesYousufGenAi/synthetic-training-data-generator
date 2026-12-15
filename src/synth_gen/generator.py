"""Schema-driven synthetic SFT dataset generator with deduplication and PII filtering."""

from __future__ import annotations

import hashlib
import re

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"\+?\d[\d\s-]{8,}\d")


def contains_pii(text: str) -> bool:
    return bool(EMAIL_RE.search(text) or PHONE_RE.search(text))


def generate_sft_records(templates: list[dict], domain: str) -> list[dict]:
    seen_hashes: set[str] = set()
    records: list[dict] = []
    for item in templates:
        prompt = item["prompt"].strip()
        completion = item["completion"].strip()
        if not prompt or not completion:
            continue
        if contains_pii(prompt) or contains_pii(completion):
            continue
        digest = hashlib.sha256(f"{prompt}::{completion}".encode("utf-8")).hexdigest()
        if digest in seen_hashes:
            continue
        seen_hashes.add(digest)
        records.append({
            "id": digest[:12],
            "domain": domain,
            "prompt": prompt,
            "completion": completion,
            "annotation_source": "synthetic_generated",
        })
    return records
