import os
import unittest

SKILL_NAME = "Instagram-AutoReply-Skill"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_DIR = os.path.join(ROOT, "skills", SKILL_NAME)


class TestSkillStructure(unittest.TestCase):

    def _path(self, *parts):
        return os.path.join(SKILL_DIR, *parts)

    def test_skill_md_exists(self):
        self.assertTrue(os.path.isfile(self._path("SKILL.md")))

    def test_skill_md_frontmatter(self):
        with open(self._path("SKILL.md"), encoding="utf-8") as f:
            lines = f.read().splitlines()
        self.assertEqual(lines[0], "---", "SKILL.md must start with ---")
        end_index = lines.index("---", 1)
        front = "\n".join(lines[1:end_index])
        self.assertIn("name:", front)
        self.assertIn("description:", front)

    def test_references_exist(self):
        required = [
            "instagram-api-guide.md",
            "keyword-matching-patterns.md",
            "reply-templates-guide.md",
            "automation-platforms.md",
            "rate-limits-safety.md",
            "compliance-guide.md",
        ]
        for ref in required:
            with self.subTest(ref=ref):
                self.assertTrue(
                    os.path.isfile(self._path("references", ref)),
                    f"Missing reference: {ref}"
                )

    def test_scripts_exist(self):
        required = [
            "generate_reply_config.py",
            "validate_skill_structure.py",
            "test_keyword_matcher.py",
        ]
        for script in required:
            with self.subTest(script=script):
                self.assertTrue(
                    os.path.isfile(self._path("scripts", script)),
                    f"Missing script: {script}"
                )

    def test_assets_exist(self):
        required = [
            "reply-config-template.json",
            "sample-replies-template.md",
            "setup-checklist.md",
        ]
        for asset in required:
            with self.subTest(asset=asset):
                self.assertTrue(
                    os.path.isfile(self._path("assets", asset)),
                    f"Missing asset: {asset}"
                )

    def test_reply_config_template_is_valid_json(self):
        import json
        path = self._path("assets", "reply-config-template.json")
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        self.assertIn("keywords", data)
        self.assertIn("limits", data)
        self.assertIsInstance(data["keywords"], list)
        self.assertGreater(len(data["keywords"]), 0)

    def test_each_keyword_has_multiple_replies(self):
        import json
        path = self._path("assets", "reply-config-template.json")
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        for kw in data["keywords"]:
            with self.subTest(trigger=kw["trigger"]):
                self.assertGreaterEqual(
                    len(kw["replies"]), 2,
                    f"Keyword '{kw['trigger']}' needs at least 2 reply variants"
                )


if __name__ == "__main__":
    unittest.main()
