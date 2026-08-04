#!/usr/bin/env python3
"""Validate Sentinel hardware manifests and public-release hygiene."""

from __future__ import annotations

import json
import re
import struct
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HARDWARE_ROOT = ROOT / "hardware"
REFERENCE_ROOT = ROOT / "reference"
THIRD_PARTY_INVENTORY = ROOT / "third-party" / "inventory.json"
FIRST_PARTY_INVENTORY = HARDWARE_ROOT / "provenance.json"
SCHEMA_VERSION = 2
MAX_GIT_FILE_BYTES = 100 * 1024 * 1024
WARN_GIT_FILE_BYTES = 50 * 1024 * 1024
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CAD_FILENAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*\.(?:step|stl|stp)$")
EMAIL_RE = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)
STEP_FILE_NAME_RE = re.compile(
    r"/\*\s*name\s*\*/\s*'([^']*)'", re.I
)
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
FILE_LISTS = {
    "step_files": ("step", {".step", ".stp"}),
    "stl_files": ("stl", {".stl"}),
}
LEGACY_FILE_LIST_KEYS = {
    "source_files",
    "interchange_files",
    "manufacturing_files",
}
ALLOWED_HARDWARE_SUFFIXES = {".json", ".md", ".step", ".stl", ".stp"}
ALLOWED_REFERENCE_SUFFIXES = {".md", ".step", ".stp", ".x_t"}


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
    assembly_dir: Path,
    manifest_path: Path,
    value: object,
    directory: str,
    suffixes: set[str],
    results: Results,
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

    if directory not in relative.parts or relative.suffix.lower() not in suffixes:
        results.error(
            f"{manifest_path.relative_to(ROOT)}: {value!r} must be a "
            f"{'/'.join(sorted(suffixes))} file inside {directory}/"
        )
        return

    target = assembly_dir / relative
    if not target.is_file():
        results.error(
            f"{manifest_path.relative_to(ROOT)}: referenced file does not exist: {value}"
        )


def validate_manifest(
    path: Path, results: Results, third_party_files: dict[Path, str]
) -> None:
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

    if data.get("schema_version") != SCHEMA_VERSION:
        results.error(
            f"{path.relative_to(ROOT)}: schema_version must be {SCHEMA_VERSION}"
        )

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

    third_party_licenses = sorted(
        {
            license_id
            for file_path, license_id in third_party_files.items()
            if file_path.parts[:2] == ("hardware", path.parent.name)
        }
    )
    expected_license = " AND ".join(
        ["CERN-OHL-P-2.0", *third_party_licenses]
    )
    license_id = data.get("license")
    if license_id != expected_license:
        results.error(
            f"{path.relative_to(ROOT)}: license must be {expected_license!r}, "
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

        for key in LEGACY_FILE_LIST_KEYS.intersection(variant):
            results.error(f"{label} uses removed field {key!r}")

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

        for key, (directory, suffixes) in FILE_LISTS.items():
            file_list = variant.get(key)
            if not isinstance(file_list, list):
                results.error(f"{label} needs a {key!r} array")
                continue
            for value in file_list:
                validate_referenced_file(
                    path.parent,
                    path,
                    value,
                    directory,
                    suffixes,
                    results,
                )

        if variant_status == "released":
            if not variant.get("step_files"):
                results.error(f"{label} is released without STEP files")
            if not variant.get("stl_files"):
                results.error(f"{label} is released without STL files")


def load_third_party_inventory(results: Results) -> dict[Path, str]:
    data = load_manifest(THIRD_PARTY_INVENTORY, results)
    materials = data.get("materials")
    if data.get("schema_version") != 1:
        results.error("third-party/inventory.json: schema_version must be 1")
    if not isinstance(materials, list):
        results.error("third-party/inventory.json: materials must be an array")
        return {}

    covered: dict[Path, str] = {}
    required = {
        "name",
        "owner",
        "license",
        "license_file",
        "upstream",
        "upstream_revision",
        "modifications",
        "files",
    }
    for index, material in enumerate(materials, start=1):
        label = f"third-party/inventory.json: material #{index}"
        if not isinstance(material, dict):
            results.error(f"{label} must be an object")
            continue
        missing = sorted(required.difference(material))
        if missing:
            results.error(f"{label} missing {', '.join(missing)}")
            continue
        if not all(
            isinstance(material[key], str) and material[key].strip()
            for key in required.difference({"files"})
        ):
            results.error(f"{label} has an empty metadata field")
            continue
        if not material["upstream"].startswith("https://"):
            results.error(f"{label} upstream must use https")
        revision = material["upstream_revision"]
        if not re.fullmatch(r"[0-9a-f]{40}", revision):
            results.error(f"{label} upstream_revision must be a full Git commit")

        license_path = ROOT / material["license_file"]
        if not license_path.is_file():
            results.error(f"{label} license file does not exist")

        files = material["files"]
        if not isinstance(files, list) or not files:
            results.error(f"{label} files must be a non-empty array")
            continue
        for value in files:
            if not isinstance(value, str) or not value:
                results.error(f"{label} has an invalid file path")
                continue
            relative = Path(value)
            if relative.is_absolute() or ".." in relative.parts:
                results.error(f"{label} has an unsafe file path {value!r}")
                continue
            if relative in covered:
                results.error(f"{label} duplicates third-party path {value!r}")
                continue
            if not (ROOT / relative).is_file():
                results.error(f"{label} file does not exist: {value}")
                continue
            covered[relative] = material["license"]
    return covered


def load_first_party_inventory(results: Results) -> dict[Path, str]:
    data = load_manifest(FIRST_PARTY_INVENTORY, results)
    materials = data.get("materials")
    if data.get("schema_version") != 1:
        results.error("hardware/provenance.json: schema_version must be 1")
    if not isinstance(materials, list):
        results.error("hardware/provenance.json: materials must be an array")
        return {}

    covered: dict[Path, str] = {}
    required = {"name", "owner", "license", "files"}
    for index, material in enumerate(materials, start=1):
        label = f"hardware/provenance.json: material #{index}"
        if not isinstance(material, dict):
            results.error(f"{label} must be an object")
            continue
        missing = sorted(required.difference(material))
        if missing:
            results.error(f"{label} missing {', '.join(missing)}")
            continue
        if not all(
            isinstance(material[key], str) and material[key].strip()
            for key in required.difference({"files"})
        ):
            results.error(f"{label} has an empty metadata field")
            continue
        if material["owner"] != "Avea Robotics":
            results.error(f"{label} owner must be 'Avea Robotics'")
        if material["license"] != "CERN-OHL-P-2.0":
            results.error(f"{label} license must be 'CERN-OHL-P-2.0'")

        files = material["files"]
        if not isinstance(files, list) or not files:
            results.error(f"{label} files must be a non-empty array")
            continue
        for value in files:
            if not isinstance(value, str) or not value:
                results.error(f"{label} has an invalid file path")
                continue
            relative = Path(value)
            if (
                relative.is_absolute()
                or ".." in relative.parts
                or relative.parts[:1] != ("hardware",)
                or relative.suffix.lower() not in {".step", ".stp", ".stl"}
            ):
                results.error(f"{label} has an invalid hardware CAD path {value!r}")
                continue
            if relative in covered:
                results.error(f"{label} duplicates first-party path {value!r}")
                continue
            if not (ROOT / relative).is_file():
                results.error(f"{label} file does not exist: {value}")
                continue
            covered[relative] = material["license"]
    return covered


def validate_repository_files(
    results: Results,
    first_party_files: dict[Path, str],
    third_party_files: dict[Path, str],
) -> None:
    overlap = sorted(first_party_files.keys() & third_party_files.keys())
    for path in overlap:
        results.error(f"{path}: listed as both first-party and third-party CAD")

    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue

        size = path.stat().st_size
        relative = path.relative_to(ROOT)
        if size > MAX_GIT_FILE_BYTES:
            results.error(f"{relative}: {size} bytes exceeds GitHub's 100 MiB limit")
        elif size > WARN_GIT_FILE_BYTES:
            results.warn(f"{relative}: {size} bytes exceeds GitHub's 50 MiB warning")

        if HARDWARE_ROOT in path.parents and path.suffix.lower() not in ALLOWED_HARDWARE_SUFFIXES:
            results.error(f"{relative}: unsupported hardware file format")
        if REFERENCE_ROOT in path.parents and path.suffix.lower() not in ALLOWED_REFERENCE_SUFFIXES:
            results.error(f"{relative}: unsupported reference file format")

        suffix = path.suffix.lower()
        if suffix == ".x_t":
            data = path.read_bytes()
            text = data.decode("latin-1", errors="ignore")
            if b"PARASOLID" not in data[:256]:
                results.error(f"{relative}: invalid or mislabeled Parasolid file")
            if EMAIL_RE.search(text):
                results.error(f"{relative}: Parasolid metadata contains an email address")
            for pattern in PRIVATE_PATH_RES:
                if pattern.search(text):
                    results.error(
                        f"{relative}: Parasolid metadata contains a workstation path"
                    )
            continue

        if suffix not in {".step", ".stl", ".stp"}:
            continue

        if HARDWARE_ROOT in path.parents:
            classifications = sum(
                relative in inventory
                for inventory in (first_party_files, third_party_files)
            )
            if classifications != 1:
                results.error(
                    f"{relative}: hardware CAD must have exactly one provenance "
                    "record"
                )
        elif REFERENCE_ROOT in path.parents and relative not in third_party_files:
            results.error(
                f"{relative}: reference CAD must be listed in "
                "third-party/inventory.json"
            )

        if not CAD_FILENAME_RE.fullmatch(path.name):
            results.error(f"{relative}: CAD filename must be lowercase kebab-case")

        if suffix == ".stl":
            data = path.read_bytes()
            binary_size_matches = False
            if len(data) >= 84:
                triangle_count = struct.unpack_from("<I", data, 80)[0]
                binary_size_matches = 84 + triangle_count * 50 == len(data)
            if not binary_size_matches:
                text = data.decode("ascii", errors="ignore").strip().lower()
                if not (
                    text.startswith("solid")
                    and "facet normal" in text
                    and text.endswith("endsolid")
                ):
                    results.error(f"{relative}: invalid or mislabeled STL file")
            continue

        text = path.read_text(encoding="latin-1", errors="ignore")
        if not text.lstrip().startswith("ISO-10303-21;"):
            results.error(f"{relative}: invalid or mislabeled STEP file")
        if "DATA;" not in text or "END-ISO-10303-21;" not in text:
            results.error(f"{relative}: incomplete STEP exchange structure")

        file_name = STEP_FILE_NAME_RE.search(text)
        if not file_name:
            results.error(f"{relative}: STEP filename metadata is missing")
        elif file_name.group(1) != path.name:
            results.error(
                f"{relative}: STEP filename metadata must be {path.name!r}, "
                f"found {file_name.group(1)!r}"
            )

        if EMAIL_RE.search(text):
            results.error(f"{relative}: STEP metadata contains an email address")
        for pattern in PRIVATE_PATH_RES:
            if pattern.search(text):
                results.error(f"{relative}: STEP metadata contains a workstation path")

        third_party_license = third_party_files.get(relative)
        if third_party_license:
            if f"SPDX-License-Identifier: {third_party_license}" not in text:
                results.error(
                    f"{relative}: expected third-party SPDX license "
                    f"{third_party_license!r}"
                )
            if "SPDX-FileCopyrightText:" not in text:
                results.error(f"{relative}: third-party copyright notice is missing")
            if "Modified " not in text:
                results.error(f"{relative}: third-party modification notice is missing")
        elif relative in first_party_files:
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
    third_party_files = load_third_party_inventory(results)
    first_party_files = load_first_party_inventory(results)
    for manifest in manifests:
        validate_manifest(manifest, results, third_party_files)
    validate_repository_files(results, first_party_files, third_party_files)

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
