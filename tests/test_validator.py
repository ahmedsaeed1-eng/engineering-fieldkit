from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import json
import subprocess
import sys
from tools.validate_pack import validate

VALID = """---
name: sample
description: Example checker.
---
## Workflow
- Do an example.
## Example
An illustrative change.
## Acceptance gate
Check expected behavior.
"""

class ValidatorTests(unittest.TestCase):
    def test_real_pack(self):
        self.assertEqual(validate(Path(__file__).resolve().parents[1]),[])
    def fixture(self, root, content=VALID, readme="[Example](skills/sample/SKILL.md)"):
        folder=root/"skills"/"sample"
        folder.mkdir(parents=True)
        path=folder/"SKILL.md"
        path.write_text(content)
        (root/"README.md").write_text(readme)
        return path
    def test_metadata(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            self.fixture(root,VALID.replace("name: sample","name: bad_name"))
            self.assertTrue(any("name" in e for e in validate(root)))
    def test_links(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            self.fixture(root,readme="[Missing](not-here.md) [Outside](../outside.md)")
            errors=validate(root)
            self.assertTrue(any("missing local link" in e for e in errors))
            self.assertTrue(any("leaves pack" in e for e in errors))
    def test_empty_acceptance(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            self.fixture(root,VALID.replace("Check expected behavior.",""))
            self.assertTrue(any("empty ## Acceptance gate" in e for e in validate(root)))
    def test_external_links_not_retrieved(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            self.fixture(root,readme="[External](https://example.invalid/nonexistent)")
            self.assertEqual(validate(root),[])
    def test_missing_frontmatter(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            self.fixture(root,"# No metadata")
            self.assertTrue(any("frontmatter" in e for e in validate(root)))

    def test_illustrative_fenced_link_is_not_resolved(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            self.fixture(root,readme="```markdown\n[Illustration](not-a-real-file.md)\n```\n[Actual](skills/sample/SKILL.md)")
            self.assertEqual(validate(root),[])

    def test_json_cli_reports_valid_and_invalid_packs(self):
        script = Path(__file__).resolve().parents[1] / "tools" / "validate_pack.py"
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            command = [sys.executable, str(script), str(root), "--json"]
            result = subprocess.run(command, capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(json.loads(result.stdout), {
                "schema_version": 1, "valid": True, "findings": []
            })
            (root / "README.md").write_text("[Missing](sample.md)")
            result = subprocess.run(command, capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 1)
            report = json.loads(result.stdout)
            self.assertFalse(report["valid"])
            self.assertIn("README.md: missing local link sample.md", report["findings"])
