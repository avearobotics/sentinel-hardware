#!/usr/bin/env python3
"""Validate Sentinel hardware manifests and public-release hygiene."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HARDWARE_ROOT = ROOT / "hardware"
MAX_GIT_FILE_BYTES = 100 * 1024 * 1024
WARN_GIT_FILE_BYTES = 50 * 1024 * 1024
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
EMAIL_RE = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)
STEP_AUTHOR_RE = re.compile(
    r"/\*\s*author\s*\*/\s*\(\s*'([^']*)'\s*\)", re.I
)
STEP_ORGANIZATION_RE = re.compile(
    r"/\*\s*organization\s*\*/\s*\(\s*'([^']*)'\s*\)", re.I
)
PRIVATE_PATH_RES = (
    re.compile(r"/home/[^/\s]+/", re.I),
    re.compile(r"/Users/[^/\s]+/", re.I),
    re.compile(r"[A-Z]:\\Users\\[^\\\s]+\\", re.I),
)
ASSEMBLY_STATUSES = {"draft", "beta", "released", "deprecated"}
VARIANT_STATUSES = {"missing", "draft", "beta", "released", "deprecated"}
FILE_LIST_KEYS = ("source_files", "interchange_files", "manufacturing_files")


class Results:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


def load_manifest(path: Path, results: Results) -> dict:
    try:
        with path.open(encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            raise ValueError("top level must be an object")
        return data
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        results.error(f"{path.relative_to(ROOT)}: cannot read JSON: {exc}")
        return {}


def validate_referenced_file(
    assembly_dir: Path, manifest_path: Path, value: object, results: Results
) -> None:
    if not isinstance(value, str) or not value:
        results.error(
            f"{manifest_path.relative_to(ROOT)}: file references must be non-empty strings"
        )
        return

    relative = Path(value)
    if relative.is_absolute() or ".." in relative.parts:
        results.error(
            f"{manifest_path.relative_to(ROOT)}: unsafe file reference {value!r}"
        )
        return

    target = assembly_dir / relative
    if not target.is_file():
        results.error(
            f"{manifest_path.relative_to(ROOT)}: referenced file does not exist: {value}"
        )


def validate_manifest(path: Path, results: Results) -> None:
    data = load_manifest(path, results)
    if not data:
        return

    required = (
        "schema_version",
        "id",
        "name",
        "status",
        "revision",
        "license",
        "summary",
        "variants",
    )
    for key in required:
        if key not in data:
            results.error(f"{path.relative_to(ROOT)}: missing {key!r}")

    assembly_id = data.get("id")
    if not isinstance(assembly_id, str) or not SLUG_RE.fullmatch(assembly_id):
        results.error(f"{path.relative_to(ROOT)}: invalid assembly id {assembly_id!r}")
    elif path.parent.name != assembly_id:
        results.error(
            f"{path.relative_to(ROOT)}: id {assembly_id!r} must match directory name"
        )

    status = data.get("status")
    if status not in ASSEMBLY_STATUSES:
        results.error(f"{path.relative_to(ROOT)}: invalid status {status!r}")

    license_id = data.get("license")
    if license_id != "CERN-OHL-P-2.0":
        results.error(
            f"{path.relative_to(ROOT)}: license must be 'CERN-OHL-P-2.0', "
            f"found {license_id!r}"
        )

    variants = data.get("variants")
    if not isinstance(variants, list) or not variants:
        results.error(f"{path.relative_to(ROOT)}: variants must be a non-empty array")
        return

    seen: set[str] = set()
    for index, variant in enumerate(variants, start=1):
        label = f"{path.relative_to(ROOT)}: variant #{index}"
        if not isinstance(variant, dict):
            results.error(f"{label} must be a table")
            continue

        variant_id = variant.get("id")
        if not isinstance(variant_id, str) or not SLUG_RE.fullmatch(variant_id):
            results.error(f"{label} has invalid id {variant_id!r}")
        elif variant_id in seen:
            results.error(f"{label} duplicates id {variant_id!r}")
        else:
            seen.add(variant_id)

        variant_status = variant.get("status")
        if variant_status not in VARIANT_STATUSES:
            results.error(f"{label} has invalid status {variant_status!r}")

        compatibility = variant.get("compatibility")
        if not isinstance(compatibility, dict) or not compatibility:
            results.error(f"{label} needs a non-empty 'compatibility' object")
        elif not all(
            isinstance(key, str)
            and key.strip()
            and isinstance(value, str)
            and value.strip()
            for key, value in compatibility.items()
        ):
            results.error(f"{label} has an invalid compatibility entry")

        for key in FILE_LIST_KEYS:
            file_list = variant.get(key)
            if not isinstance(file_list, list):
                results.error(f"{label} needs a {key!r} array")
                continue
            for value in file_list:
                validate_referenced_file(path.parent, path, value, results)

        if variant_status == "released":
            if not variant.get("source_files"):
                results.error(f"{label} is released without editable source files")
            if not variant.get("manufacturing_files"):
                results.error(f"{label} is released without manufacturing files")


def validate_repository_files(results: Results) -> None:
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue

        size = path.stat().st_size
        relative = path.relative_to(ROOT)
        if size > MAX_GIT_FILE_BYTES:
            results.error(f"{relative}: {size} bytes exceeds GitHub's 100 MiB limit")
        elif size > WARN_GIT_FILE_BYTES:
            results.warn(f"{relative}: {size} bytes exceeds GitHub's 50 MiB warning")

        if path.suffix.lower() not in {".step", ".stp"}:
            continue

        text = path.read_text(encoding="latin-1", errors="ignore")
        if EMAIL_RE.search(text):
            results.error(f"{relative}: STEP metadata contains an email address")
        for pattern in PRIVATE_PATH_RES:
            if pattern.search(text):
                results.error(f"{relative}: STEP metadata contains a workstation path")

        author = STEP_AUTHOR_RE.search(text)
        if not author:
            results.error(f"{relative}: STEP author metadata is missing")
        elif author.group(1) != "Avea Robotics":
            results.error(
                f"{relative}: STEP author must be 'Avea Robotics', "
                f"found {author.group(1)!r}"
            )

        organization = STEP_ORGANIZATION_RE.search(text)
        if not organization:
            results.error(f"{relative}: STEP organization metadata is missing")
        elif organization.group(1) != "Avea Robotics":
            results.error(
                f"{relative}: STEP organization must be 'Avea Robotics', "
                f"found {organization.group(1)!r}"
            )

        if "SPDX-License-Identifier: CERN-OHL-P-2.0" not in text:
            results.error(f"{relative}: STEP SPDX license notice is missing")


def main() -> int:
    results = Results()
    if not (ROOT / "LICENSE").is_file():
        results.error("LICENSE is missing")
    manifests = sorted(HARDWARE_ROOT.glob("*/manifest.json"))
    if not manifests:
        results.error("No hardware manifests found")
    for manifest in manifests:
        validate_manifest(manifest, results)
    validate_repository_files(results)

    for warning in results.warnings:
        print(f"WARNING: {warning}")
    for error in results.errors:
        print(f"ERROR: {error}")

    print(
        f"Validated {len(manifests)} manifest(s): "
        f"{len(results.errors)} error(s), {len(results.warnings)} warning(s)"
    )
    return 1 if results.errors else 0


if __name__ == "__main__":
    sys.exit(main())
