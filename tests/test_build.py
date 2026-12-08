import io
import json
import re
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

import build


class BuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.version, cls.zip_path, cls.plugin, cls.outputs = build.build_outputs()

    def test_pack_has_same_runtime_rules_and_limits(self):
        prefix = "free-portable-pack/"
        project = self.outputs[prefix + "PROJECT-INSTRUCTIONS.md"].decode()
        compact = self.outputs[prefix + "COMPACT-PROMPT.txt"].decode()
        self.assertLess(len(compact), len(project))
        self.assertLessEqual(len(project), build.PROJECT_LIMIT)
        for name in build.RULES:
            rule = build.read(f"core/{name}")
            self.assertIn(rule.strip(), project)
            self.assertEqual(self.plugin[f"skills/polyrefine/references/{name}"], rule.encode())
        for path in self.outputs:
            if path.startswith(prefix):
                self.assertEqual(self.outputs[path], self.outputs[path.replace(prefix, "dist/portable-pack/", 1)])

    def test_zip_rejects_sibling(self):
        data = io.BytesIO(self.outputs[self.zip_path])
        with ZipFile(data, "a") as archive:
            archive.writestr("README.md", "Not part of the plugin")
        with self.assertRaisesRegex(ValueError, "one public-plugin root"):
            build.validate_zip(data.getvalue(), self.plugin, self.version)

    def test_both_prompts_include_acceptance_regression_examples(self):
        for name in ("PROJECT-INSTRUCTIONS.md", "COMPACT-PROMPT.txt"):
            with self.subTest(prompt=name):
                prompt = self.outputs[f"free-portable-pack/{name}"].decode()
                self.assertLess(prompt.index("Hard rules"), prompt.index("Pipeline"))
                self.assertIn("reply only: Ready.", prompt)
                self.assertIn("I need your help. / 私にはあなたの助けが必要です。", prompt)
                case_05 = prompt.split("05 — “Anh đã gửi tài liệu cho em rồi.”", 1)[1]
                example = case_05.split("Either side can be the speaker.", 1)[0]
                self.assertEqual(
                    [line.strip("*") for line in example.splitlines() if line.strip()],
                    [
                        "Interpretation A",
                        "Refined English", "I've already sent you the document.",
                        "Japanese", "私はもうあなたに資料を送りました。",
                        "Simplified Chinese", "我已经把文件发给你了。",
                        "Interpretation B",
                        "Refined English", "You've already sent me the document.",
                        "Japanese", "あなたはもう私に資料を送りました。",
                        "Simplified Chinese", "你已经把文件发给我了。",
                        "Ambiguity Note",
                    ],
                )
                self.assertIn("明日それを確認してください。 ZH: 请明天检查一下它。", prompt)
                self.assertIn("Keep H2T-301 bare in all three versions", prompt)

    def test_both_prompts_distinguish_dummy_it_and_singular_they(self):
        for name in ("PROJECT-INSTRUCTIONS.md", "COMPACT-PROMPT.txt"):
            with self.subTest(prompt=name):
                prompt = self.outputs[f"free-portable-pack/{name}"].decode()
                self.assertIn("Omit dummy “it” only in Japanese and Chinese; keep it in English.", prompt)
                self.assertIn("Keep dummy “it” in English", prompt)
                self.assertIn("Keep singular “they” singular.", prompt)
                self.assertIn("referential it → それ / 它, even if unresolved", prompt)
                self.assertIn("plural they → 彼ら / 他们", prompt)
                self.assertIn("gender-neutral singular equivalent such as その人 / 那个人", prompt)

    def test_both_prompts_preserve_case_12_accusation(self):
        for name in ("PROJECT-INSTRUCTIONS.md", "COMPACT-PROMPT.txt"):
            with self.subTest(prompt=name):
                prompt = self.outputs[f"free-portable-pack/{name}"].decode()
                self.assertIn("他们正在诈骗我们。 Omit Soft Alternative.", prompt)
                self.assertIn("not generic 欺骗", prompt)
                self.assertIn("never replace the accused act with a milder or broader verb", prompt)

    def test_smoke_example_checks_the_specific_scam_accusation(self):
        examples = self.outputs["free-portable-pack/TEST-EXAMPLES.md"].decode()
        row = next(line for line in examples.splitlines() if "They are scaming us." in line)
        self.assertIn("他们正在诈骗我们。", row)
        self.assertIn("not generic 欺骗", row)
        self.assertIn("adds doubt or replaces “scamming” with a milder or broader verb", row)

    def test_both_prompts_include_live_acceptance_guards(self):
        for name in ("PROJECT-INSTRUCTIONS.md", "COMPACT-PROMPT.txt"):
            with self.subTest(prompt=name):
                prompt = self.outputs[f"free-portable-pack/{name}"].decode()
                for guard in (
                    "can ≠ could", "including “you” in polite questions",
                    "clock times X前に", "calendar days/dates Xより前に or Xの前に",
                    "3日より前に, not 3日前に", "never までに. ZH: X之前.",
                    "currency codes, amounts and numeric dates verbatim",
                    "Translate date words without changing the date",
                    "passive or neutral construction without inventing an actor",
                    "add necessity, expectations", "A completed act is not a decision to act.",
                    "each material reading a full Interpretation, not just a note",
                    "A includes you; B excludes you", "including Ambiguity Note",
                    "on its own line", "an unnamed single person and an unnamed group",
                    "include each supported reading and identify its referent in every language",
                    "split by whether it includes the listener",
                    "Do not add this split to reported speech.",
                    "that target only, even for non-English source",
                    "Use a passive or neutral wording if the source omits the actor.",
                    "No identifiable language → Ambiguity Note only",
                    "do not echo the input or add translation labels",
                    "reported “would wait” → 待つと, not 待つつもりだと",
                    "Match source tone and length",
                    "Short thanks → Thanks (EN).",
                    "Copy the source layout line-for-line in each language",
                    "Raw lists stay as raw lines in order",
                    "Keep URLs byte-for-byte, including link targets",
                ):
                    self.assertIn(guard, prompt)

    def test_zip_excludes_maintainer_distribution_rules(self):
        self.assertTrue((build.ROOT / "core/DISTRIBUTION.md").is_file())
        with ZipFile(io.BytesIO(self.outputs[self.zip_path])) as archive:
            self.assertNotIn(
                "public-plugin/skills/polyrefine/references/DISTRIBUTION.md",
                archive.namelist(),
            )

    def test_zip_rejects_restricted_text_in_nested_reference(self):
        path = "skills/polyrefine/references/MASTER-RULES.md"
        for text in (b"Available for FrEe.", b"An unPoRtAbLe example."):
            with self.subTest(text=text):
                plugin = self.plugin | {path: text}
                message = f"Restricted text in plugin file: public-plugin/{path}"
                with self.assertRaisesRegex(ValueError, re.escape(message)):
                    build.validate_zip(build.make_zip(plugin), plugin, self.version)

    def test_zip_accepts_free_as_part_of_a_word(self):
        plugin = self.plugin | {"skills/polyrefine/references/MASTER-RULES.md": b"Freedom"}
        build.validate_zip(build.make_zip(plugin), plugin, self.version)

    def test_listing_rejects_excessive_short_description(self):
        manifest = json.loads(self.plugin["plugin.json"])
        manifest["extensions"]["com.openai"]["interface"]["shortDescription"] = "x" * 31
        with self.assertRaisesRegex(ValueError, "shortDescription"):
            build.validate_manifest(manifest, self.version)

    def test_check_detects_stale_files_without_overwriting(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            build.materialize(root, self.outputs, check=False)
            build.materialize(root, self.outputs, check=True)
            changed = root / "free-portable-pack/COMPACT-PROMPT.txt"
            changed.write_text("stale", encoding="utf-8")
            obsolete = root / "public-plugin/obsolete.md"
            obsolete.touch()
            with self.assertRaises(ValueError) as context:
                build.materialize(root, self.outputs, check=True)
            self.assertIn(changed.name, str(context.exception))
            self.assertIn(obsolete.name, str(context.exception))
            self.assertEqual(changed.read_text(encoding="utf-8"), "stale")

    def test_acceptance_suite_has_all_cases_and_results(self):
        cases = build.read("tests/TEST-CASES.md")
        results = build.read("tests/EXPECTED-RESULTS.md").split(
            "## Draft target-language candidates", 1
        )[0]
        sections = re.split(r"^## .+ \((\d+)\)$", cases, flags=re.MULTILINE)
        self.assertEqual(sections[1::2], ["10", "10", "8", "8", "8", "6", "6", "5"])
        for count, section in zip(sections[1::2], sections[2::2]):
            self.assertEqual(len(re.findall(r"^\*\*Test (\d+)", section, re.MULTILINE)), int(count))
        expected = [f"{number:02}" for number in range(1, 62)]
        self.assertEqual(sorted(re.findall(r"^\*\*Test (\d+)", cases, re.MULTILINE)), expected)
        self.assertEqual(sorted(re.findall(r"^\| (\d+) \|", results, re.MULTILINE)), expected)
