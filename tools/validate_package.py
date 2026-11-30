#!/usr/bin/env python3
"""Validate this package's structure, local links, metadata and Python syntax.

This is a static package check, not a test of writing quality or host activation.
Python 3.9+; standard library only. It does not alter the package.
"""

import ast
from datetime import date
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

from eval_cases import validate_suite


DOI = re.compile(r"10\.\d{4,9}/[^\s]+\Z", re.I)
CORPUS_ID = re.compile(r"[a-z][a-z0-9_-]*\Z")
ACCESS_SCOPES = {"full_text", "partial_full_text", "abstract_only", "metadata_only"}


def web_url(value):
    if not isinstance(value, str):
        return False
    parsed = urlsplit(value)
    return parsed.scheme == "https" and bool(parsed.netloc) and not re.search(r"\s", value)


def validate_corpus(manifest):
    """Return format errors and record IDs; no live citation claim is verified."""
    errors, ids = [], set()
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or data.get("schema_version") != 1:
            return ["Corpus manifest must have schema_version 1"], ids
        records = data.get("records")
        if not isinstance(records, list) or not records:
            return ["Corpus manifest records must be a nonempty list"], ids
        required = {"id", "title", "authors", "year", "venue", "doi", "publisher_url", "fulltext_url", "accessed_on", "access_scope", "version_note", "source_locations", "narrative_moves", "figure_moves", "transferable_lessons", "limits"}
        for record in records:
            if not isinstance(record, dict):
                errors.append("Corpus record must be an object")
                continue
            cid = record.get("id")
            label = "Corpus " + str(cid) + ": "
            if not isinstance(cid, str) or not CORPUS_ID.fullmatch(cid):
                errors.append(label + "invalid ID")
            elif cid in ids:
                errors.append(label + "duplicate ID")
            else:
                ids.add(cid)
            missing = required - set(record)
            if missing:
                errors.append(label + "missing fields: " + ", ".join(sorted(missing)))
            for name in ("title", "venue", "version_note"):
                if not isinstance(record.get(name), str) or not record[name].strip():
                    errors.append(label + "empty " + name)
            authors = record.get("authors")
            if not isinstance(authors, list) or not authors or not all(isinstance(item, str) and item.strip() for item in authors):
                errors.append(label + "authors must be a nonempty string list")
            if type(record.get("year")) is not int or not 1900 <= record["year"] <= 2200:
                errors.append(label + "invalid publication year")
            if not isinstance(record.get("doi"), str) or not DOI.fullmatch(record["doi"]):
                errors.append(label + "invalid DOI format (use the DOI, not a URL)")
            if not web_url(record.get("publisher_url")):
                errors.append(label + "publisher_url must be an HTTPS URL")
            scope = record.get("access_scope")
            if scope not in ACCESS_SCOPES:
                errors.append(label + "invalid access_scope")
            fulltext = record.get("fulltext_url")
            if fulltext is not None and not web_url(fulltext):
                errors.append(label + "fulltext_url must be an HTTPS URL or null")
            if scope in {"full_text", "partial_full_text"} and not web_url(fulltext):
                errors.append(label + "full-text access requires a fulltext_url")
            try:
                date.fromisoformat(record.get("accessed_on", ""))
            except (TypeError, ValueError):
                errors.append(label + "invalid accessed_on date")
            locations = record.get("source_locations")
            if not isinstance(locations, list):
                errors.append(label + "source_locations must be a list")
            else:
                if scope in {"full_text", "partial_full_text"} and not locations:
                    errors.append(label + "full-text access requires source locators")
                for location in locations:
                    if not isinstance(location, dict) or not isinstance(location.get("locator"), str) or not location["locator"].strip():
                        errors.append(label + "source location needs a locator")
                    elif location.get("figure") is not None and not isinstance(location["figure"], str):
                        errors.append(label + "figure locator must be a string or null")
            for name in ("narrative_moves", "figure_moves", "transferable_lessons", "limits"):
                items = record.get(name)
                if not isinstance(items, list) or not all(isinstance(item, str) and item.strip() for item in items):
                    errors.append(label + name + " must be a string list")
                elif name in {"transferable_lessons", "limits"} and not items:
                    errors.append(label + name + " must not be empty")
    except (OSError, ValueError, UnicodeError, TypeError) as exc:
        errors.append("Corpus manifest: " + str(exc))
    return errors, ids


def validate(root):
    root = Path(root).resolve()
    errors = []
    skill = root / "skills" / "academic-writer"
    expected = skill / "SKILL.md"
    discovered = sorted((root / "skills").rglob("SKILL.md"))
    if discovered != [expected]:
        errors.append("Expected exactly one installable skills/academic-writer/SKILL.md")
    if not expected.is_file():
        return errors
    text = expected.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append("Missing frontmatter")
    else:
        fields = {}
        for line in match.group(1).splitlines():
            key, sep, value = line.partition(":")
            if not sep or key in fields:
                errors.append("Invalid or duplicate frontmatter field")
            fields[key] = value.strip()
        if set(fields) != {"name", "description"} or fields.get("name") != "academic-writer":
            errors.append("Unexpected frontmatter keys or skill name")
        try:
            description = json.loads(fields.get("description", ""))
            if not isinstance(description, str) or not 20 <= len(description) <= 1024:
                errors.append("Description must be a useful quoted string of at most 1024 characters")
        except (ValueError, TypeError):
            errors.append("This package uses a JSON-compatible quoted YAML description")
    if len(text.splitlines()) > 500:
        errors.append("SKILL.md exceeds 500 lines")
    metadata = skill / "agents" / "openai.yaml"
    if not metadata.is_file():
        errors.append("Missing agents/openai.yaml")
    else:
        ui = {}
        for name, raw in re.findall(r"^  (display_name|short_description|default_prompt): (.+)$", metadata.read_text(encoding="utf-8"), re.M):
            try:
                ui[name] = json.loads(raw)
            except ValueError:
                errors.append("Invalid quoted interface value: " + name)
        if set(ui) != {"display_name", "short_description", "default_prompt"}:
            errors.append("Missing UI interface fields")
        if not 25 <= len(ui.get("short_description", "")) <= 64:
            errors.append("UI short description must be 25–64 characters")
        if "$academic-writer" not in ui.get("default_prompt", ""):
            errors.append("Default prompt must mention $academic-writer")
    manifest = skill / "corpus" / "manifest.json"
    corpus_errors, corpus_ids = validate_corpus(manifest)
    errors.extend(corpus_errors)
    for path in sorted(root.rglob("*")):
        if any(part in {".git", "__pycache__", ".pytest_cache"} for part in path.relative_to(root).parts):
            continue
        if path.is_symlink():
            errors.append("Package symlink: " + str(path.relative_to(root)))
            continue
        if not path.is_file():
            continue
        if path.suffix == ".py":
            try:
                ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            except (SyntaxError, UnicodeError) as exc:
                errors.append(str(exc))
        if path.suffix == ".md":
            contents = path.read_text(encoding="utf-8")
            for target in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", contents):
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                destination = (path.parent / unquote(parsed.path)).resolve()
                if root.resolve() not in [destination, *destination.parents]:
                    errors.append("Local link leaves package: " + target)
                elif not destination.exists():
                    errors.append(str(path.relative_to(root)) + " has missing link: " + target)
                elif destination == manifest.resolve() and parsed.fragment and unquote(parsed.fragment) not in corpus_ids:
                    errors.append(str(path.relative_to(root)) + " references missing corpus ID: " + unquote(parsed.fragment))
            # Catch routed module/profile paths written as inline code, as well
            # as links. Ignore templates such as profiles/<field>.md.
            for target in re.findall(r"`((?:references|profiles|corpus|assets)/[a-zA-Z0-9_./-]+\.(?:md|json))`", contents):
                if skill == path.parent or skill in path.parents:
                    destination = (skill / target).resolve()
                    if skill not in destination.parents or not destination.is_file():
                        errors.append(str(path.relative_to(root)) + " has missing routed path: " + target)
            if path.parent == skill / "profiles":
                for line in re.findall(r"^Corpus IDs:\s*(.+)$", contents, re.M):
                    for cid in re.findall(r"[a-z][a-z0-9_-]+", line):
                        if cid not in corpus_ids:
                            errors.append(str(path.relative_to(root)) + " references missing corpus ID: " + cid)
    for required in ["LICENSE", "VERSION", "README.md", "README.en.md", "THIRD_PARTY_NOTICES.md"]:
        if not (root / required).is_file():
            errors.append("Missing " + required)
    for folder in ["references", "assets", "scripts", "profiles", "corpus"]:
        if not (skill / folder).is_dir():
            errors.append("Missing skill directory: " + folder)
    errors.extend(validate_suite(root / "tests" / "scientific_narrative_cases"))
    return errors


def main():
    root = Path(__file__).resolve().parents[1]
    errors = validate(root)
    if errors:
        for error in errors:
            print("ERROR: " + error, file=sys.stderr)
        return 1
    print("Package structure valid: one skill; local/routed links, metadata, corpus records, evaluation fixtures and Python syntax checked.")
    print("No model behavior, scientific quality, live citation accuracy or host discovery is certified by this check.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
