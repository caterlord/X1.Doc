"""Write a release documentation review to the source repository's job summary."""

import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote


MANUAL_REPOSITORY = "https://github.com/caterlord/X1.Doc"
STALE_MARKERS = re.compile(
    r"\bcoming soon\b|即[將将]推出|敬[請请]期待|\bv\d+\.\d+(?:\.\d+)?(?:\+|\b)",
    re.IGNORECASE,
)


def normalize(text):
    return " " + " ".join(re.findall(r"\w+", text.casefold())) + " "


def stable_releases(pages):
    releases = [
        release
        for page in pages
        for release in page
        if release["published_at"] and not release["draft"] and not release["prerelease"]
    ]
    return sorted(releases, key=lambda release: (release["published_at"], release["id"]))


def manual_findings(notes):
    normalized_notes = normalize(notes)
    titles = []
    flagged = []
    roots = [Path("docs"), *sorted(Path("i18n").glob("*/docusaurus-plugin-content-docs/current"))]
    for root in roots:
        for path in sorted(root.rglob("*.md*")):
            # The Version Notes step checks release history separately from stale guidance.
            if path.suffix not in {".md", ".mdx"} or "release-notes" in path.relative_to(root).parts:
                continue
            content = path.read_text(encoding="utf-8")
            if root == Path("docs") and content.startswith("---\n"):
                front_matter = content.split("\n---", 1)[0]
                title = re.search(r"^title:[ \t]*(.+)$", front_matter, re.MULTILINE)
                if title and normalize(title[1]) in normalized_notes:
                    titles.append(path)
            if STALE_MARKERS.search(content):
                flagged.append(path)
    return titles, flagged


def print_pages(heading, paths, docs_revision):
    print(f"\n### {heading} ({len(paths)})")
    if not paths:
        print("\nNo matches from this scan.")
        return
    print()
    for path in paths[:25]:
        print(f"- [{path}]({MANUAL_REPOSITORY}/blob/{docs_revision}/{quote(path.as_posix())})")
    if len(paths) > 25:
        print(f"- {len(paths) - 25} more. Search the manual for these markers during review.")


def main():
    releases = stable_releases(json.load(sys.stdin))
    release_tag = os.environ["RELEASE_TAG"]
    index = next((index for index, release in enumerate(releases) if release["tag_name"] == release_tag), None)
    if index is None:
        sys.exit("No published stable GitHub Release matches the requested tag.")

    release = releases[index]
    source = f'{os.environ["GITHUB_SERVER_URL"]}/{os.environ["GITHUB_REPOSITORY"]}'
    tag_path = quote(release_tag, safe="")
    docs_revision = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    titles, flagged = manual_findings(release.get("body") or "")

    print("## Documentation review")
    print(f"\n[Release notes]({source}/releases/tag/{tag_path}) · "
          f"[Manual revision]({MANUAL_REPOSITORY}/tree/{docs_revision})")
    if index:
        previous_tag = quote(releases[index - 1]["tag_name"], safe="")
        print(f"\n[Compare with the preceding stable release by publication date]"
              f"({source}/compare/{previous_tag}...{tag_path})")
    else:
        print("\nThis is the first published stable release. Review its scope from the release notes and tagged source.")

    print("""
- Check the release notes and source changes for customer-facing workflows and labels. Exclude X1 Control Plane and internal-only changes.
- Identify pages to add, update, or remove across all five locales. Review permissions, screenshots, and links for affected workflows.
- Add a dated Version Notes entry in all five languages, even when the steps stay the same. Follow the [release checklist](https://github.com/caterlord/X1.Doc/blob/main/AGENTS.md#release-update-checklist-must-follow).
- Fold version-specific instructions into the normal steps when they become the release baseline. Keep release history in Version Notes.
- Record the pages that need changes or confirm that the manual already covers the release.""")

    print_pages("English page titles mentioned in the release notes", titles, docs_revision)
    print_pages("Pages with possible rollout or version wording", flagged, docs_revision)


if __name__ == "__main__":
    main()
