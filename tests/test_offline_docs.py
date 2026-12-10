"""Check offline deliverables and local Markdown links."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


class GuideParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.external_assets = []
        self.scripts = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script":
            self.scripts += 1
        for attr in ("src", "href"):
            value = attrs.get(attr, "")
            if value.startswith(("https://", "http://", "//")):
                self.external_assets.append(value)


class OfflineDocumentationTests(unittest.TestCase):
    def test_relative_markdown_links_resolve(self):
        missing = []
        for markdown in ROOT.rglob("*.md"):
            if ".git" in markdown.parts:
                continue
            for match in LINK_RE.finditer(markdown.read_text(encoding="utf-8")):
                target = match.group(1).strip().strip("<>").split("#", 1)[0].split("?", 1)[0]
                if not target or target.startswith(("https://", "http://", "mailto:")):
                    continue
                candidate = (markdown.parent / target).resolve()
                if not candidate.exists():
                    missing.append(f"{markdown.relative_to(ROOT).as_posix()} -> {target}")
        self.assertEqual(missing, [])

    def test_langfuse_does_not_capture_raw_prompt_or_response(self):
        source = (ROOT / "langfuse" / "langfuse-integration.py").read_text(encoding="utf-8")
        self.assertNotIn("input=prompt,", source)
        self.assertNotIn("output=response_text,", source)
        self.assertEqual(source.count("capture_input=False, capture_output=False"), 3)
    def test_offline_html_has_no_remote_assets_or_scripts(self):
        parser = GuideParser()
        parser.feed((ROOT / "guide" / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(parser.external_assets, [])
        self.assertEqual(parser.scripts, 0)


if __name__ == "__main__":
    unittest.main()