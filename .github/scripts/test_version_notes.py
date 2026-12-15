"""Regression checks for the release hook and the documentation PR check."""

from contextlib import redirect_stdout
from io import StringIO
import unittest
from unittest.mock import patch

import version_notes as notes


GUIDE = "### 2026-12-13 · POS guide update\nChoose the tablet mode."
RELEASE = "### 2026-12-14 · POS v1.9.3\nResume the initial sync."


def translated(text):
    return {locale: notes.entries(text) for locale in notes.NOTES}


class ReleaseTests(unittest.TestCase):
    def test_existing_callers_and_rollout_without_a_github_release(self):
        self.assertEqual(notes.release_id("org/X1.AgentPlugins", "v0.9.2", ""), ("plugin", "0.9.2"))
        self.assertEqual(notes.release_id("org/X1.POS", "1.9.3", ""), ("pos", "1.9.3"))
        self.assertEqual(notes.release_id("", "", "hq@2026-11-21"), ("hq", "2026-11-21"))
        for tag, public_id in [("", ""), ("v1.9.3", "pos@1.9.3"), ("", "pos@latest"), ("", "hq@2026-02-30")]:
            with self.subTest(tag=tag, public_id=public_id), self.assertRaises(ValueError):
                notes.release_id("org/X1.POS", tag, public_id)

    def test_plugin_release_and_pos_guide_share_a_heading(self):
        for label in ("plugin", "插件", "外掛程式"):
            item = notes.Entry("2026-12-12", f"X1 HQ {label} v0.9.2 and POS guide updates", "Connect Gemini.")
            self.assertTrue(notes.covers(item, "plugin", "0.9.2"))
            self.assertFalse(notes.covers(item, "pos", "0.9.2"))
            self.assertFalse(notes.covers(item, "hq", "0.9.2"))

    def test_date_requires_a_release_heading(self):
        for title in ("X1 HQ Release", "X1 HQ 更新", "HQ guide update"):
            item = notes.Entry("2026-11-21", title, "Update the receipt logo.")
            self.assertEqual(notes.covers(item, "hq", item.day), title != "HQ guide update")
            self.assertFalse(notes.covers(item, "hq", "2026-11-22"))

    def test_grouped_patches_and_separate_versions(self):
        item = notes.Entry("2026-11-13", "HQ plugin v0.8.11–v0.8.18", "Connect the assistant.")
        for patch in (10, 11, 15, 18, 19):
            self.assertEqual(notes.covers(item, "plugin", f"0.8.{patch}"), 11 <= patch <= 18)
        self.assertFalse(notes.covers(item, "plugin", "0.9.15"))
        item = notes.Entry("2026-11-14", "POS v1.8.9 and v1.8.7", "Retry a payment.")
        self.assertTrue(notes.covers(item, "pos", "1.8.7"))
        self.assertFalse(notes.covers(item, "pos", "1.8.8"))

    def test_earlier_pos_version_first_headings(self):
        for title in ("(v1.7.13 POS Rebuild)", "（v1.7.13 POS 重新發布）"):
            item = notes.Entry("2026-05-09", title, "Reopen the order.")
            self.assertTrue(notes.covers(item, "pos", "1.7.13"))

    def test_version_must_be_exact_and_explained_in_a_dated_entry(self):
        for text in (
            GUIDE + "\nAlso included from POS v1.9.3",
            RELEASE.replace("1.9.3", "1.9.30"),
            RELEASE.replace("1.9.3", "1.9.3-rc1"),
            RELEASE.splitlines()[0] + "\n{/* pending */}\n## November 2026\nOlder text",
            "<!--\n" + RELEASE + "\n-->",
            "```md\n" + RELEASE + "\n```",
        ):
            with self.subTest(text=text):
                self.assertFalse(any(notes.covers(item, "pos", "1.9.3") for item in notes.entries(text)))

    def test_summary_names_missing_translations_and_inconsistent_dates(self):
        items = translated(RELEASE)
        with redirect_stdout(StringIO()) as summary:
            notes.check_release(items, "pos", "1.9.3")
            self.assertEqual(summary.getvalue().count("/release-notes/version-notes.md"), 5)
            items["zh-SG"] = []
            with self.assertRaisesRegex(ValueError, "Missing Version Notes in zh-SG"):
                notes.check_release(items, "pos", "1.9.3")
            items["zh-SG"] = notes.entries(RELEASE.replace("12-14", "12-15"))
            with self.assertRaisesRegex(ValueError, "dates differ"):
                notes.check_release(items, "pos", "1.9.3")


class PullRequestTests(unittest.TestCase):
    def check(self, items, path="docs/client/settings.md", body=""):
        def git(command, **kwargs):
            if command[1] == "diff":
                return path.encode() + b"\0"
            self.assertEqual(command[1], "show")
            return GUIDE

        with patch("version_notes.subprocess.check_output", side_effect=git):
            notes.check_pr(items, "base", body)

    def test_manual_changes_need_a_shared_new_or_expanded_entry(self):
        for path in ("docs/client/settings.md", "static/img/hq/demo.png", "static/img/manual/demo.png",
                     "i18n/zh-TW/docusaurus-plugin-content-docs/current/hq/shop.mdx"):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "Manual changes"):
                self.check(translated(GUIDE), path)
        self.check(translated(RELEASE + "\n\n" + GUIDE))
        self.check(translated(GUIDE + "\nSelect the product first."))
        partial = translated(GUIDE + "\nSelect the product first.")
        partial["zh-CN"] = notes.entries(GUIDE)
        with self.assertRaisesRegex(ValueError, "Manual changes"):
            self.check(partial)

    def test_comments_and_whitespace_do_not_count(self):
        with self.assertRaisesRegex(ValueError, "Manual changes"):
            self.check(translated(GUIDE + "\n\n{/* another edit */}"), body="Version-Notes-Exemption:  ")

    def test_exemption_does_not_allow_mismatched_dates_or_versions(self):
        reason = "Version-Notes-Exemption: Corrected a spelling mistake."
        with redirect_stdout(StringIO()):
            self.check(translated(GUIDE), body=reason)
        for text in (GUIDE, RELEASE.replace("1.9.3", "1.9.4"), RELEASE.replace("POS", "HQ")):
            items = translated(RELEASE)
            items["zh-HK"] = notes.entries(text)
            with self.assertRaisesRegex(ValueError, "zh-HK"):
                self.check(items, path=str(notes.NOTES["en"]), body=reason)

    def test_infrastructure_changes_need_no_release_entry(self):
        self.check(translated(GUIDE), ".github/workflows/docs-ci.yml")
        self.check(translated(GUIDE), "static/img/logo.svg")
        self.check(translated(GUIDE), str(notes.NOTES["zh-HK"]))
