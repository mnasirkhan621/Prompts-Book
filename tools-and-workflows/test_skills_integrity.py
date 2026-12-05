#!/usr/bin/env python3
"""
Repository integrity tests for skills frontmatter, SKILLS_CATALOG sync,
relative markdown links, and binary-free commits.
"""

import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = REPO_ROOT / ".claude" / "skills"
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
BINARY_EXTS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".gif",
    ".mp4",
    ".mov",
    ".mp3",
    ".wav",
    ".pdf",
    ".docx",
    ".woff2",
    ".ttf",
    ".blend",
    ".glb",
}


class TestSkillsIntegrity(unittest.TestCase):
    def test_all_skills_have_valid_unique_frontmatter(self):
        skill_files = sorted(SKILLS_DIR.glob("*/SKILL.md"))
        self.assertGreaterEqual(len(skill_files), 175)

        names = []
        for sf in skill_files:
            text = sf.read_text(encoding="utf-8")
            m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
            self.assertIsNotNone(m, f"Missing YAML frontmatter in {sf}")
            fm = m.group(1)
            nm = re.search(r"^name:\s*(.+)$", fm, re.M)
            dm = re.search(r"^description:\s*(.+)$", fm, re.M)
            self.assertIsNotNone(nm, f"Missing name field in {sf}")
            self.assertIsNotNone(dm, f"Missing description field in {sf}")
            names.append(nm.group(1).strip("\"' "))

        dupes = sorted(n for n in set(names) if names.count(n) > 1)
        self.assertEqual(dupes, [], f"Duplicate skill names found: {dupes}")

    def test_catalog_covers_every_skill_directory(self):
        catalog = (REPO_ROOT / "SKILLS_CATALOG.md").read_text(encoding="utf-8")
        listed = set(re.findall(r"\(\.claude/skills/([^/]+)/SKILL\.md\)", catalog))
        actual = {p.parent.name for p in SKILLS_DIR.glob("*/SKILL.md")}
        self.assertEqual(actual - listed, set(), "Skills missing from SKILLS_CATALOG.md")
        self.assertEqual(listed - actual, set(), "Stale skills in SKILLS_CATALOG.md")

    def test_no_broken_relative_links(self):
        roots = [
            REPO_ROOT / "README.md",
            REPO_ROOT / "SKILLS_CATALOG.md",
            REPO_ROOT / "THIRD_PARTY_NOTICES.md",
            REPO_ROOT / "video-generation",
            SKILLS_DIR,
            REPO_ROOT / "tools-and-workflows",
        ]
        md_files = []
        for r in roots:
            if r.is_file():
                md_files.append(r)
            else:
                md_files.extend(sorted(r.rglob("*.md")))

        broken = []
        for mf in md_files:
            cleaned = re.sub(r"```.*?```", "", mf.read_text(encoding="utf-8"), flags=re.S)
            for raw in LINK_RE.findall(cleaned):
                target = raw.strip().split()[0].strip("<>")
                if target.startswith(("http://", "https://", "mailto:", "#", "conversation://", "file://")):
                    continue
                path_part = target.split("#")[0]
                if not path_part:
                    continue
                if not (mf.parent / path_part).resolve().exists():
                    broken.append((str(mf.relative_to(REPO_ROOT)), raw))

        self.assertEqual(broken, [], f"Broken relative links found: {broken[:10]}")

    def test_no_committed_binary_assets_in_tracked_trees(self):
        scan_roots = [
            SKILLS_DIR,
            REPO_ROOT / "video-generation",
            REPO_ROOT / "audio-generation",
            REPO_ROOT / "visuals-and-storyboards",
            REPO_ROOT / "tools-and-workflows",
        ]
        found = []
        for root in scan_roots:
            for p in root.rglob("*"):
                if p.is_file() and p.suffix.lower() in BINARY_EXTS:
                    found.append(str(p.relative_to(REPO_ROOT)))
        self.assertEqual(found, [], f"Binary assets found: {found[:10]}")


if __name__ == "__main__":
    unittest.main()
