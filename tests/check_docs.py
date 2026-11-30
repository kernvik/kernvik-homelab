"""Проверка структуры и локальных ссылок документации."""
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
LABS = [
    "01-linux", "02-docker", "03-ssh-git", "04-monitoring",
    "05-incident", "06-persistence", "07-integration", "08-backup",
]


class DocumentationTests(unittest.TestCase):
    def test_labs(self):
        index = (ROOT / "README.md").read_text(encoding="utf-8")
        for i, folder in enumerate(LABS, 1):
            with self.subTest(lab=folder):
                doc = (ROOT / folder / "README.md").read_text(encoding="utf-8")
                self.assertTrue(doc.startswith(f"# {i:02d}. "))
                self.assertIn(f"{folder}/README.md", index)
                for heading in ["## Задача", "## Результат", "## Критерии приёмки"]:
                    self.assertIn(heading, doc)
                status = "Частично проверено" if i in (7, 8) else "Проверено"
                self.assertIn(f"**Статус:** {status}\n", doc)
                self.assertIn("- [x]", doc)
                if i in (7, 8):
                    self.assertIn("- [ ]", doc)
        self.assertIn("Частично проверено", index)

    def test_local_links_and_fences(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            with self.subTest(file=path.relative_to(ROOT)):
                doc = path.read_text(encoding="utf-8")
                self.assertEqual(sum(line.startswith("\x60\x60\x60") for line in doc.splitlines()) % 2, 0)
                links = re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", doc)
                links += re.findall(r'<img\s+[^>]*src="([^"]+)"', doc)
                for link in links:
                    if link.startswith(("https://", "http://", "#")):
                        continue
                    target = (path.parent / link.split("#", 1)[0]).resolve()
                    self.assertTrue(target.is_relative_to(ROOT))
                    self.assertTrue(target.is_file(), f"{path}: {link}")

    def test_banner(self):
        svg = ET.parse(ROOT / "assets/kernvik-banner.svg").getroot()
        self.assertEqual(svg.tag, "{http://www.w3.org/2000/svg}svg")
        self.assertFalse(any(el.tag.endswith("}script") for el in svg.iter()))


if __name__ == "__main__":
    unittest.main(verbosity=2)
