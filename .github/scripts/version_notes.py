"""Check the manual at release time and proposed manual changes in PRs."""

from datetime import date
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from typing import NamedTuple


ROOTS = {"en": Path("docs")}
for locale in ("zh-HK", "zh-CN", "zh-TW", "zh-SG"):
    ROOTS[locale] = Path("i18n") / locale / "docusaurus-plugin-content-docs/current"
NOTES = {locale: root / "release-notes/version-notes.md" for locale, root in ROOTS.items()}

# Match the product next to its version. A plugin release can also mention a POS guide.
LABELS = {
    "pos": r"POS",
    "hq": r"HQ",
    "plugin": r"HQ (?:plugin|外掛程式|插件)",
    "assistant": r"HQ (?:assistant|agent|助理|助手)",
    "site": r"X1 (?:website|網站|网站)",
    "docs": r"X1 (?:docs|手冊|手册)",
}
PRODUCTS = {"agentplugins": "plugin", "hq.agent": "assistant", "marketingsite": "site", "doc": "docs"}
DAY = r"[0-9]{4}-[0-9]{2}-[0-9]{2}"
VERSION = r"[0-9]+(?:\.[0-9]+){1,3}"
TAG = rf"v({VERSION})(?![a-z0-9.+_-])"
RELEASES = {
    product: re.compile(
        rf"(?<![a-z0-9]){label}\s+(?:{TAG}(?:\s*(–|and|和|及|與|与)\s*{TAG})?|release\b|更新|發佈|發布|发布)",
        re.I,
    )
    for product, label in LABELS.items()
}


class Entry(NamedTuple):
    day: str
    title: str
    body: str

    def releases(self):
        # Early POS headings put the version first, e.g. "(v1.7.13 POS Rebuild)".
        title = re.sub(rf"^[(（](v{VERSION}) POS\b", r"POS \1", self.title)
        for product, pattern in RELEASES.items():
            for first, join, last in pattern.findall(title):
                # Unversioned releases must explicitly say "release" in the heading.
                yield product, first or self.day, join == "–", last

    @property
    def key(self):
        return self.day, tuple(self.releases()), tuple(re.findall(TAG, self.title))


def entries(text):
    # Exclude comments, custom heading IDs and examples from the coverage check.
    text = re.sub(r"\{/\*.*?\*/\}|<!--.*?-->|^```.*?^```[^\n]*", "", text, flags=re.S | re.M)
    result = []
    for section in re.split(r"(?=^#{1,3} )", text, flags=re.M):
        heading, _, body = section.partition("\n")
        match = re.fullmatch(rf"### ({DAY})(?![0-9])(.+)", heading)
        if match:
            day, title = match.groups()
            date.fromisoformat(day)
            result.append(Entry(day, title.strip(), " ".join(body.split())))
    return result


def read_notes():
    return {
        locale: entries(path.read_text(encoding="utf-8")) if path.is_file() else []
        for locale, path in NOTES.items()
    }


def release_id(repository, tag, public_release):
    if bool(tag) == bool(public_release):
        raise ValueError("Provide exactly one of release-tag or public-release.")
    if tag:
        source = repository.split("/")[-1].lower().removeprefix("x1.")
        product, value = PRODUCTS.get(source, source), tag
    else:
        product, _, value = public_release.partition("@")
    value = value.removeprefix("v")
    if product not in LABELS or not re.fullmatch(rf"{VERSION}|{DAY}", value):
        raise ValueError("Use a public product and version or release date, e.g. pos@1.9.3 or hq@2026-11-21.")
    if re.fullmatch(DAY, value):
        date.fromisoformat(value)
    return product, value


def covers(item, product, value):
    if not re.search(r"\w", item.body):
        return False
    for name, first, is_range, last in item.releases():
        if name != product:
            continue
        if value in (first, last):
            return True
        # Older entries group consecutive patches, e.g. v0.8.11–v0.8.18.
        if is_range and "." in value:
            start, patch, end = (tuple(map(int, v.split("."))) for v in (first, value, last))
            if start[:-1] == patch[:-1] == end[:-1] and start < patch < end:
                return True
    return False


def check_release(notes, product, value):
    print(f"## Version Notes for {product}@{value}")
    print("\n| Locale | Matching release date |")
    print("| --- | --- |")
    matches = []
    missing = []
    for locale, items in notes.items():
        days = {item.day for item in items if covers(item, product, value)}
        matches.append(days)
        if not days:
            missing.append(locale)
        url = f"https://github.com/caterlord/X1.Doc/blob/main/{NOTES[locale]}"
        print(f"| [{locale}]({url}) | {', '.join(sorted(days)) or '**Missing**'} |")
    if not set.intersection(*matches):
        problem = f"Missing Version Notes in {', '.join(missing)}" if missing else "Release dates differ across locales"
        print(
            f"\n**{problem}.** Update the dated entry and its explanation in all five languages. "
            "Follow the [release checklist](https://github.com/caterlord/X1.Doc/blob/main/AGENTS.md"
            "#release-update-checklist-must-follow), merge the manual PR and run the review again. "
            "Keep private release evidence in the source repository."
        )
        raise ValueError(problem + ". See the review summary for the five Version Notes files.")


def manual_page(path):
    if path.startswith(("static/img/manual/", "static/img/hq/")):
        return True
    file = Path(path)
    return file.suffix in {".md", ".mdx"} and file not in NOTES.values() and any(
        root in file.parents for root in ROOTS.values()
    )


def check_pr(notes, base, body):
    expected = [item.key for item in notes["en"]]
    for locale, items in notes.items():
        if not items or any(not re.search(r"\w", item.body) for item in items):
            raise ValueError(f"Expected dated Version Notes with an explanation in {NOTES[locale]}")
        if [item.key for item in items] != expected:
            raise ValueError(f"Match the dates, products, versions and order of English Version Notes in {NOTES[locale]}.")

    paths = subprocess.check_output(
        ["git", "diff", "--name-only", "--no-renames", "-z", base, "--"]
    ).decode().split("\0")
    if not any(manual_page(path) for path in paths):
        return
    if re.search(r"^Version-Notes-Exemption:[ \t]*\S[^\r\n]*\w", body, re.M | re.I):
        print("Review the Version Notes exemption in the PR description.")
        return

    # Allow a release to grow across multiple PRs on the same date.
    changes = []
    for locale, path in NOTES.items():
        previous = subprocess.check_output(["git", "show", f"{base}:{path}"], text=True)
        before = {item.body for item in entries(previous)}
        changes.append({item.key for item in notes[locale] if item.body not in before})
    if not set.intersection(*changes):
        raise ValueError(
            "Manual changes need a new or expanded dated Version Notes entry in all five languages. "
            "For a correction, give the reason on a Version-Notes-Exemption: line in the PR description."
        )


def main():
    if sys.argv[1:] == ["release"]:
        product, value = release_id(
            os.getenv("GITHUB_REPOSITORY", ""), os.getenv("RELEASE_TAG", ""), os.getenv("PUBLIC_RELEASE", "")
        )
        check_release(read_notes(), product, value)
    elif sys.argv[1:] == ["pr"]:
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
        pr = event["pull_request"]
        check_pr(read_notes(), pr["base"]["sha"], pr["body"] or "")
    else:
        sys.exit("Usage: version_notes.py {release|pr}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        if os.getenv("GITHUB_ACTIONS") == "true":
            print(f"::error title=Version Notes::{error}", file=sys.stderr)
            sys.exit(1)
        sys.exit(str(error))
