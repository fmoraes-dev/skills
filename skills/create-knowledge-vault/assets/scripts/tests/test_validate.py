"""Tests for validate.py. Run from the project directory:

    python -m unittest discover -s tests -v
    VALIDATE_NO_YAML=1 python -m unittest discover -s tests -v

CKV_ASSETS points at the skill's assets/vault/ (default: the create-knowledge-vault checkout).
"""
import contextlib
import datetime
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "validate.py")
sys.path.insert(0, os.path.dirname(HERE))
import validate as V  # noqa: E402

ASSETS = os.environ.get(
    "CKV_ASSETS", "/mnt/projects/create-knowledge-vault/skills/create-knowledge-vault/assets/vault")
TODAY = datetime.date.today().isoformat()
TYPE_ROWS = """\
| source | sources | | knowledge | source.md | Summary and provenance of one captured artefact |
| concept | concepts | | knowledge | default.md | One idea, term, model or mechanism |
| reference | references | contract, spec, glossary, cheatsheet, pointer | knowledge | default.md | Stable lookup material |
| workflow | workflows | | knowledge | default.md | Repeatable procedure |
| decision | decisions | | decision | default.md | An explicit choice with rationale |
| task | tasks | | work | default.md | Actionable work item |
| project | projects | | knowledge | default.md | Bounded effort and its hub |
| entity | entities | person, organization, product, service, tool | knowledge | default.md | A named thing with identity over time |
| pattern | patterns | | knowledge | default.md | Recurring solution or anti-pattern |
| question | questions | | knowledge | default.md | Open question or knowledge gap |
| index | indexes | | knowledge | default.md | Curated map of other notes |
| note | notes | | knowledge | default.md | Inbox for unclassified material |
| log | | | log | log.md | Run log (lives in logs/) |"""
VALUES = {
    "TYPE_ROWS": TYPE_ROWS,
    "SOURCE_KINDS": "article, post, video, transcript, document, pdf, meeting, repository, conversation",
    "LINK_STYLE": "wikilink",
    "DATE": TODAY,
    "VAULT_NAME": "Demo Vault",
    "DOMAIN": "demo",
    "LANGUAGE": "English",
    "ACTOR": "Test Runner",
    "VAULT_PATH": "/home/alice/vaults/demo",
    "REMOTE": "none",
}
RENAMES = {"gitignore": ".gitignore", "gitattributes": ".gitattributes", "cursor-rule.mdc": ".cursor/rules/vault.mdc"}


def fill(text):
    def repl(m):
        name = m.group(1)
        if name == "UUID":
            return str(uuid.uuid4())
        if name.startswith("EXTRA_"):
            return ""
        return VALUES.get(name, name.replace("_", " ").capitalize())
    return re.sub(r"__([A-Z][A-Z0-9_]*)__", repl, text)


def build_base(dest):
    """Scaffold a vault from the real assets the way the skill does; templates keep their {{...}}."""
    for dp, _, fns in os.walk(ASSETS):
        for fn in fns:
            src = os.path.join(dp, fn)
            rel = os.path.relpath(src, ASSETS).replace(os.sep, "/")
            out = os.path.join(dest, *RENAMES.get(rel, rel).split("/"))
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(src, encoding="utf-8") as f:
                text = f.read()
            with open(out, "w", encoding="utf-8", newline="\n") as f:
                f.write(fill(text))
    for d in ("raw", "raw/processed", "raw/promoted", "raw/assets", "wiki", "logs"):
        os.makedirs(os.path.join(dest, d), exist_ok=True)
        open(os.path.join(dest, d, ".gitkeep"), "w").close()
    os.makedirs(os.path.join(dest, "_system", "scripts"), exist_ok=True)
    shutil.copy(SCRIPT, os.path.join(dest, "_system", "scripts", "validate.py"))


def note(type_="concept", fm_extra="", body="", drop=(), **over):
    fields = {"id": '"%s"' % uuid.uuid4(), "title": '"A note"', "type": type_, "status": "draft",
              "created": TODAY, "updated": TODAY, "schema_version": "1", "summary": '"One line."'}
    fields.update(over)
    fm = "".join("%s: %s\n" % (k, v) for k, v in fields.items() if k not in drop)
    return "---\n%s%s---\n\n# A note\n\n%s\n\n## Timeline\n\n- **%s** | Test Runner — Created.\n" % (
        fm, fm_extra, body, TODAY)


def raw(status="raw-captured", fm_extra=""):
    return ('---\nid: "%s"\ntitle: "Capture"\nprocessing_status: %s\ncaptured: "%sT10:00:00Z"\n'
            'source:\n  kind: article\n  url: ""\n%s---\n\nCaptured text {{not a placeholder}}.\n'
            % (uuid.uuid4(), status, TODAY, fm_extra))


@unittest.skipUnless(os.path.isdir(ASSETS), "skill assets not found; set CKV_ASSETS")
class VaultTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="ckv-validate-")
        cls.base = os.path.join(cls.tmp, "base")
        build_base(cls.base)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def vault(self, files=None):
        root = tempfile.mkdtemp(dir=self.tmp)
        os.rmdir(root)
        shutil.copytree(self.base, root, symlinks=True)
        for rel, text in (files or {}).items():
            self.write(root, rel, text)
        return root

    @staticmethod
    def write(root, rel, text):
        path = os.path.join(root, *rel.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)

    def run_validate(self, root):
        """Findings from the active parser; with PyYAML installed, the built-in parser must agree."""
        findings, _ = V.validate(root)
        if V.yaml is not None:
            saved, V.yaml = V.yaml, None
            try:
                self.assertEqual(V.validate(root)[0], findings, "PyYAML and built-in parser disagree")
            finally:
                V.yaml = saved
        return findings

    def assertChecks(self, root, expected, count=None):
        findings = self.run_validate(root)
        self.assertEqual({f["check"] for f in findings}, set(expected), json.dumps(findings, indent=1))
        if count is not None:
            self.assertEqual(len(findings), count, json.dumps(findings, indent=1))
        return findings

    def assertClean(self, root):
        self.assertChecks(root, set())


class TestBaseFixture(VaultTest):
    def test_real_assets_have_zero_findings(self):
        self.assertClean(self.base)

    def test_default_root_is_two_levels_above_script(self):
        out = subprocess.run([sys.executable, os.path.join(self.base, "_system", "scripts", "validate.py")],
                             capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("Summary: 0 errors, 0 warnings", out.stdout)


class TestChecks(VaultTest):
    """One passing and at least one failing fixture per check; each failure trips only its check."""

    def test_c01(self):
        self.assertClean(self.vault({"wiki/concepts/ok.md": note(fm_extra="tags: [a, \"b\", '[[SCHEMA]]']\n")}))
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(fm_extra="alias: &a x\n")}), {"C01"}, 1)
        self.assertChecks(self.vault({"wiki/concepts/bad.md": "# No frontmatter\n"}), {"C01"}, 1)
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(fm_extra='tags: ["unterminated\n')}), {"C01"}, 1)

    def test_c02(self):
        self.assertClean(self.vault({"wiki/concepts/ok.md": note()}))
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(drop=("summary",))}), {"C02"}, 1)
        self.assertChecks(self.vault({"raw/bad.md": raw().replace("captured: ", "captured_at: ")}), {"C02"}, 1)

    def test_c03(self):
        self.assertClean(self.vault({"logs/%s-run.md" % TODAY: note("log", status="passed")}))
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note("widget")}), {"C03"}, 1)
        self.assertChecks(self.vault({"logs/bad.md": note("concept", status="passed")}), {"C03"}, 1)

    def test_c04(self):
        self.assertClean(self.vault({"wiki/concepts/deeper/ok.md": note()}))
        self.assertChecks(self.vault({"wiki/decisions/bad.md": note(status="draft")}), {"C04"}, 1)

    def test_c05(self):
        self.assertClean(self.vault({"wiki/references/ok.md": note("reference", kind="spec")}))
        self.assertChecks(self.vault({"wiki/references/bad.md": note("reference", kind="essay")}), {"C05"}, 1)

    def test_c06(self):
        self.assertClean(self.vault({"wiki/tasks/ok.md": note("task", status="open")}))
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(status="open")}), {"C06"}, 1)

    def test_c07(self):
        self.assertClean(self.vault({"wiki/concepts/ok.md": note(priority="high", confidence="low")}))
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(priority="urgent")}), {"C07"}, 1)
        self.assertChecks(self.vault({"raw/bad.md": raw().replace("kind: article", "kind: tweet")}), {"C07"}, 1)

    def test_c08(self):
        self.assertClean(self.vault({"wiki/concepts/ok.md": note(id='"%s"' % str(uuid.uuid4()).upper())}))
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(id='"%s"' % uuid.uuid1())}), {"C08"}, 1)
        dup = '"%s"' % uuid.uuid4()
        self.assertChecks(self.vault({"wiki/concepts/a.md": note(id=dup), "wiki/concepts/b.md": note(id=dup)}),
                          {"C08"}, 2)

    def test_c09(self):
        body = "Inline `{{title}}` and `__NAME__`.\n\n```\n{{date}} __VAULT_NAME__\n```\n"
        self.assertClean(self.vault({"wiki/concepts/ok.md": note(body=body)}))
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(body="Hello {{title}}.")}), {"C09"}, 1)
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(title='"__TITLE__"')}), {"C09"}, 1)

    def test_c10(self):
        body = ("See [[SCHEMA]], [[SCHEMA#Settings|the schema]], [[_system/INDEX]], [[_system/INDEX.md]], "
                "[schema](../../_system/SCHEMA.md#settings), [web](https://example.com) and [top](#a-note).\n"
                "`[[not-checked]]`")
        rel = 'relations:\n  related_to: ["[[SCHEMA]]"]\n'
        self.assertClean(self.vault({"wiki/concepts/ok.md": note(fm_extra=rel, body=body)}))
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(body="See [[missing-note]].")}), {"C10"}, 1)
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(body="See [[schema]].")}), {"C10"}, 1)
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(body="See [x](../missing.md).")}), {"C10"}, 1)
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(fm_extra='relations:\n  part_of: ["[[nope]]"]\n')}),
                          {"C10"}, 1)
        ambiguous = {"wiki/concepts/dup.md": note(), "wiki/patterns/dup.md": note("pattern"),
                     "wiki/concepts/bad.md": note(body="See [[dup]].")}
        self.assertChecks(self.vault(ambiguous), {"C10"}, 1)

    def test_c10_path_style(self):
        def path_vault(files):
            root = self.vault(files)
            schema = os.path.join(root, "_system", "SCHEMA.md")
            with open(schema, encoding="utf-8") as f:
                text = f.read().replace("| link_style | wikilink |", "| link_style | path |")
            with open(schema, "w", encoding="utf-8") as f:
                f.write(text)
            return root
        ok = 'relations:\n  related_to: ["_system/SCHEMA.md"]\n'
        bad = 'relations:\n  related_to: ["wiki/concepts/missing.md"]\n'
        self.assertClean(path_vault({"wiki/concepts/ok.md": note(fm_extra=ok)}))
        self.assertChecks(path_vault({"wiki/concepts/bad.md": note(fm_extra=bad)}), {"C10"}, 1)

    def test_c11(self):
        self.assertClean(self.vault({"wiki/concepts/ok.md": note(fm_extra="relations:\n  part_of: []\n")}))
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(fm_extra="relations:\n  inspired_by: []\n")}),
                          {"C11"}, 1)

    def test_c12(self):
        def source(raw_file):
            return note("source", fm_extra="source:\n  kind: article\n  raw_file: \"%s\"\n" % raw_file)
        self.assertClean(self.vault({"raw/processed/cap.md": raw("processed"),
                                     "wiki/sources/ok.md": source("raw/processed/cap.md")}))
        self.assertChecks(self.vault({"wiki/sources/bad.md": source("raw/processed/missing.md")}), {"C12"}, 1)
        att = 'attachments: ["raw/assets/missing.png"]\n'
        self.assertChecks(self.vault({"raw/bad.md": raw(fm_extra=att)}), {"C12"}, 1)

    def test_c13(self):
        self.assertClean(self.vault({"wiki/concepts/ok.md": note(body="## Related work\n")}))
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(body="## Relations\n\n- x\n")}), {"C13"}, 1)

    def test_c14(self):
        self.assertClean(self.vault({"logs/%s-run.md" % TODAY: note("log", status="passed").split("## Timeline")[0]}))
        no_timeline = note().split("## Timeline")[0]
        self.assertChecks(self.vault({"wiki/concepts/bad.md": no_timeline}), {"C14"}, 1)
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note() + "\n## Later\n"}), {"C14"}, 1)

    def test_c15(self):
        self.assertClean(self.vault({"raw/a.md": raw("partial"), "raw/promoted/b.md": raw("promoted")}))
        self.assertChecks(self.vault({"raw/processed/bad.md": raw("raw-captured")}), {"C15"}, 1)
        self.assertChecks(self.vault({"raw/bad.md": raw("done")}), {"C15"}, 1)

    def test_c16(self):
        self.assertClean(self.vault({"wiki/concepts/ok.md": note(body="Path `/home/alice/x` in code.")}))
        findings = self.assertChecks(self.vault({"wiki/concepts/bad.md": note(body="Stored in /mnt/data/x.")}),
                                     {"C16"}, 1)
        self.assertEqual(findings[0]["severity"], "warning")
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(body="See C:\\Users\\me.")}), {"C16"}, 1)

    @unittest.skipUnless(shutil.which("git"), "git not installed")
    def test_c16_tracked_settings_local(self):
        root = self.vault({".claude/settings.local.json": "{}"})
        git_init(root)  # .gitignore excludes the file, so force-add it as a careless writer would
        subprocess.run(["git", "-C", root, "add", "-f", ".claude/settings.local.json"], check=True)
        self.assertChecks(root, {"C16"}, 1)

    def test_c17(self):
        self.assertClean(self.vault({"wiki/concepts/ok.md": note(created='"%s"' % TODAY)}))
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(created="2026-1-5")}), {"C17"}, 1)
        self.assertChecks(self.vault({"wiki/concepts/bad.md": note(updated="2026-02-30")}), {"C17"}, 1)

    def test_c18(self):
        self.assertClean(self.vault())  # wiki/.gitkeep is a file, not a folder
        root = self.vault()
        os.makedirs(os.path.join(root, "wiki", "widgets"))
        self.assertChecks(root, {"C18"}, 1)

    def test_c19(self):
        skill = {".agents/skills/vault-capture/SKILL.md": "# Capture\n"}
        self.assertClean(self.vault(dict(skill, **{".cursor/skills/vault-capture/SKILL.md": "# Capture\n"})))
        self.assertChecks(self.vault(dict(skill, **{".claude/skills/vault-capture/SKILL.md": "# Changed\n"})),
                          {"C19"}, 1)
        self.assertChecks(self.vault(dict(skill, **{".claude/skills": "../.agents/skills"})), {"C19"}, 1)
        self.assertChecks(self.vault(dict(skill, **{".cursor/skills/other/SKILL.md": "x"})), {"C19"}, 2)
        good, bad = self.vault(skill), self.vault(dict(skill, **{"elsewhere/x/SKILL.md": "x"}))
        try:
            for root, target in ((good, ".agents"), (bad, "elsewhere")):
                os.makedirs(os.path.join(root, ".claude"))
                os.symlink(os.path.join("..", target, "skills" if target == ".agents" else ""),
                           os.path.join(root, ".claude", "skills"))
        except (OSError, NotImplementedError):
            self.skipTest("symlinks unavailable")
        self.assertClean(good)
        self.assertChecks(bad, {"C19"}, 1)

    def test_c20(self):
        self.assertClean(self.vault({"_templates/extra.md": '---\ntitle: "{{title}}"\n---\n{{content}}\n'}))
        self.assertChecks(self.vault({"_templates/bad.md": '---\ntitle: {{title}}\n---\n'}), {"C20"}, 1)


class TestCli(VaultTest):
    def cli(self, root, *args):
        out = subprocess.run([sys.executable, SCRIPT, "--root", root] + list(args), capture_output=True, text=True)
        return out.returncode, out.stdout, out.stderr

    def test_json_exit_codes_and_strict(self):
        root = self.vault({"wiki/concepts/bad.md": note(body="See [[missing]]."),
                           "wiki/concepts/warn.md": note(body="In /home/alice.")})
        code, out, _ = self.cli(root, "--json")
        self.assertEqual(code, 1)
        data = json.loads(out)
        self.assertEqual({tuple(sorted(f)) for f in data}, {("check", "line", "message", "path", "severity")})
        warn_only = self.vault({"wiki/concepts/warn.md": note(body="In /home/alice.")})
        self.assertEqual(self.cli(warn_only)[0], 0)
        self.assertEqual(self.cli(warn_only, "--strict")[0], 1)
        code, out, _ = self.cli(root)
        self.assertIn("wiki/concepts/bad.md\n", out)
        self.assertRegex(out, r"Summary: 1 errors, 1 warnings in \d+ files \(C10: 1, C16: 1\)")

    def test_c00_schema_table_missing(self):
        root = self.vault()
        schema = os.path.join(root, "_system", "SCHEMA.md")
        with open(schema, encoding="utf-8") as f:
            text = f.read().replace("## Status sets", "## Status groups")
        with open(schema, "w", encoding="utf-8") as f:
            f.write(text)
        code, out, _ = self.cli(root, "--json")
        self.assertEqual(code, 2)
        self.assertEqual(json.loads(out)[0]["check"], "C00")

    def test_usage_error(self):
        self.assertEqual(self.cli(self.base, "--bogus")[0], 2)
        self.assertEqual(self.cli(os.path.join(self.tmp, "nope"))[0], 2)

    @unittest.skipUnless(shutil.which("git"), "git not installed")
    def test_changed(self):
        root = self.vault({"wiki/concepts/old.md": note(body="See [[missing]].")})
        git_init(root)
        self.write(root, "wiki/concepts/new.md", note(body="See [[also-missing]]."))
        code, out, _ = self.cli(root, "--changed", "--json")
        self.assertEqual(code, 1)
        self.assertEqual([f["path"] for f in json.loads(out)], ["wiki/concepts/new.md"])

    def test_changed_without_git_falls_back(self):
        root = self.vault({"wiki/concepts/bad.md": note(body="See [[missing]].")})
        env = dict(os.environ, GIT_CEILING_DIRECTORIES=os.path.dirname(root))
        out = subprocess.run([sys.executable, SCRIPT, "--root", root, "--changed"],
                             capture_output=True, text=True, env=env)
        self.assertEqual(out.returncode, 1)
        self.assertIn("checking all files", out.stderr)

    def test_never_writes(self):
        root = self.vault({"wiki/concepts/bad.md": note(body="See [[missing]].")})
        before = snapshot(root)
        self.cli(root, "--json")
        self.assertEqual(snapshot(root), before)


class TestYamlSubset(unittest.TestCase):
    SUPPORTED = [
        'a: 1\nb: "two"\nc: \'thr\'\'ee\'\nd: [x, "y", \'[[z]]\', ]\ne:\nf: true\ng: ~\nh: 1.5\ni: 2026-12-15\n',
        "m:\n  n:\n    o: p  # comment\n  q: []\nlist:\n- a\n- b\nnested:\n  - k: v\n    w: x\n  - plain\n",
        'u: "\\u00e9 \\"q\\" \\\\"\nurl: http://example.com/a#b\nt: It\'s fine # trailing\nyes: no\nempty: ""\n',
    ]
    UNSUPPORTED = {
        "a: &x 1\n": "anchor", "a: *x\n": "alias", "a: !tag x\n": "tag", "a: |\n  text\n": "block scalar",
        "a: >\n  text\n": "block scalar", "a: {b: 1}\n": "flow mapping", "a: [[b]]\n": "nested flow",
        "a: b\n  c\n": "multi-line", 'a: "b\n  c"\n': "multi-line", "a: [b,\n  c]\n": "multi-line",
        "a: b: c\n": "nested mapping", "a: 0x1f\n": "number form", "a: <<\n": "unsupported construct",
        "a: =\n": "unsupported construct",
    }

    def test_supported_matches_pyyaml(self):
        for text in self.SUPPORTED:
            got = V.parse_yaml(text)
            if V.yaml is not None:
                self.assertEqual(got, V.yaml.load(text, Loader=V._Loader), text)
        self.assertEqual(V.parse_yaml(self.SUPPORTED[0])["d"], ["x", "y", "[[z]]"])

    def test_unsupported_constructs_are_named(self):
        for text, construct in self.UNSUPPORTED.items():
            with self.assertRaises(V.YamlError, msg=text) as ctx:
                V.parse_yaml(text)
            self.assertIn(construct, str(ctx.exception), text)


def git_init(root):
    for cmd in (["init", "-q"], ["add", "-A"],
                ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "init"]):
        subprocess.run(["git", "-C", root] + cmd, check=True, capture_output=True)


def snapshot(root):
    out = {}
    for dp, _, fns in os.walk(root):
        for fn in fns:
            p = os.path.join(dp, fn)
            st = os.stat(p)
            out[p] = (st.st_size, st.st_mtime_ns)
    return out


if __name__ == "__main__":
    unittest.main()
