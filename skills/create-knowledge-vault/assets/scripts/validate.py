#!/usr/bin/env python3
"""Validate a knowledge vault against the tables in its _system/SCHEMA.md.

Usage: python _system/scripts/validate.py [--root PATH] [--changed] [--json] [--strict]

Python >= 3.9, standard library only. PyYAML is used when importable (set
VALIDATE_NO_YAML=1 to force the built-in parser). Read-only; no network.
Exit 0: no errors. 1: errors (or warnings with --strict). 2: usage, schema (C00) or internal error.
"""
import argparse
import datetime
import json
import os
import posixpath
import re
import subprocess
import sys
import traceback
from collections import Counter, defaultdict
from urllib.parse import unquote

yaml = None
if os.environ.get("VALIDATE_NO_YAML", "") in ("", "0"):
    try:
        import yaml
        yaml.CSafeLoader  # shortcut: pure-Python PyYAML misses the 10k-notes-in-10s budget, so only libyaml is used
    except (ImportError, AttributeError):
        yaml = None
if yaml is not None:
    class _Loader(yaml.CSafeLoader):
        pass
    # Dates stay strings so both parsers return the same values; C17 checks the format.
    _Loader.yaml_implicit_resolvers = {
        k: [r for r in v if not r[0].endswith(":timestamp")]
        for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()}

SKIP_DIRS = {".git", ".obsidian", ".trash", ".agents", ".claude", ".cursor", "node_modules"}
ROOT_FILES = {"AGENTS.md", "CLAUDE.md", "README.md"}
REQUIRED = "id title type status created updated schema_version summary".split()
RAW_REQUIRED = "id title processing_status captured".split()
TABLES = {
    "Settings": ("setting", "value"),
    "Note types": ("type", "folder", "kinds", "statuses", "template", "description"),
    "Status sets": ("set", "values"),
    "Other vocabularies": ("field", "values"),
    "Relations": ("key", "meaning"),
}
UUID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$", re.I)
PLACEHOLDER_RE = re.compile(r"\{\{.*?\}\}|__[A-Z][A-Z0-9_]*__")
WIKILINK_RE = re.compile(r"\[\[([^\[\]\n]*)\]\]")
MDLINK_RE = re.compile(r"!?\[[^\]\n]*\]\(\s*(<[^>\n]*>|[^)\s]*)[^)\n]*\)")
ABSPATH_RE = re.compile(r"(?<![\w.~/\\-])(?:/(?:mnt|home|Users)/|[A-Za-z]:\\)")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"(`+)(?!`).*?(?<!`)\1(?!`)")
H2_RE = re.compile(r"^##[ \t]+(.*?)[ \t#]*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class SchemaError(Exception):
    pass


# ---------------------------------------------------------------- YAML subset

class YamlError(Exception):
    def __init__(self, msg, line):
        super().__init__(msg)
        self.line = line


BOOLS = {s: b for b, words in ((True, "yes Yes YES true True TRUE on On ON"),
                               (False, "no No NO false False FALSE off Off OFF"))
         for s in words.split()}
NULLS = {"~", "null", "Null", "NULL"}
# PyYAML's YAML 1.1 int/float resolvers; only the decimal forms are supported.
YAML_INT_RE = re.compile(r"^(?:[-+]?0b[0-1_]+|[-+]?0[0-7_]+|[-+]?(?:0|[1-9][0-9_]*)"
                         r"|[-+]?0x[0-9a-fA-F_]+|[-+]?[1-9][0-9_]*(?::[0-5]?[0-9])+)$")
YAML_FLOAT_RE = re.compile(r"^(?:[-+]?(?:[0-9][0-9_]*)\.[0-9_]*(?:[eE][-+][0-9]+)?"
                           r"|\.[0-9][0-9_]*(?:[eE][-+][0-9]+)?"
                           r"|[-+]?[0-9][0-9_]*(?::[0-5]?[0-9])+\.[0-9_]*"
                           r"|[-+]?\.(?:inf|Inf|INF)|\.(?:nan|NaN|NAN))$")
KEY_RE = re.compile(r"""^(?P<k>"(?:[^"\\]|\\.)*"|'(?:[^']|'')*'|[^\s#'"\[\]{},&*!|>%@`?:-][^:#]*?)"""
                    r"""[ \t]*:(?:[ \t]+(?P<v>.*))?$""")
UNSUPPORTED = {"&": "anchor", "*": "alias", "!": "tag", "|": "block scalar (multi-line string)",
               ">": "block scalar (multi-line string)", "{": "flow mapping", "%": "directive",
               "@": "reserved indicator '@'", "`": "reserved indicator '`'"}


def parse_yaml(text, first_line=1):
    """Parse the supported YAML subset; raise YamlError naming anything else."""
    lines = []
    for n, raw in enumerate(text.split("\n"), first_line):
        s = raw.rstrip()
        body = s.lstrip(" ")
        if not body or body.startswith("#"):
            continue
        if body[0] == "\t":
            raise YamlError("tab indentation is not allowed", n)
        lines.append([n, len(s) - len(body), body])
    if not lines:
        return None
    value, i = _block(lines, 0, lines[0][1])
    if i < len(lines):
        raise YamlError("unexpected indentation", lines[i][0])
    return value


def _is_item(s):
    return s == "-" or s.startswith("- ")


def _block(lines, i, ind):
    return (_seq if _is_item(lines[i][2]) else _map)(lines, i, ind)


def _map(lines, i, ind):
    out = {}
    while i < len(lines) and lines[i][1] == ind:
        n, _, s = lines[i]
        m = KEY_RE.match(s)
        if not m:
            raise YamlError("expected 'key: value', got %r" % s[:60], n)
        key, v = _scalar(m.group("k"), n), m.group("v")
        i += 1
        if v is None or v.startswith("#"):
            if i < len(lines) and lines[i][1] > ind:
                out[key], i = _block(lines, i, lines[i][1])
            elif i < len(lines) and lines[i][1] == ind and _is_item(lines[i][2]):
                out[key], i = _seq(lines, i, ind)
            else:
                out[key] = None
        else:
            out[key] = _scalar(v, n)
            if i < len(lines) and lines[i][1] > ind:
                raise YamlError("unsupported construct: multi-line scalar (or bad indentation)", lines[i][0])
    return out, i


def _seq(lines, i, ind):
    out = []
    while i < len(lines) and lines[i][1] == ind and _is_item(lines[i][2]):
        n, _, s = lines[i]
        rest = s[1:].lstrip(" ")
        if not rest or rest.startswith("#"):
            i += 1
            value = None
            if i < len(lines) and lines[i][1] > ind:
                value, i = _block(lines, i, lines[i][1])
        elif _is_item(rest):
            raise YamlError("unsupported construct: nested sequence on one line", n)
        elif KEY_RE.match(rest):
            lines[i] = [n, ind + len(s) - len(rest), rest]  # "- k: v" is a mapping at the key's column
            value, i = _map(lines, i, lines[i][1])
        else:
            value = _scalar(rest, n)
            i += 1
            if i < len(lines) and lines[i][1] > ind:
                raise YamlError("unsupported construct: multi-line scalar (or bad indentation)", lines[i][0])
        out.append(value)
    return out, i


def _quoted(v, n):
    if v[0] == "'":
        m = re.match(r"'((?:[^']|'')*)'", v)
        if m:
            return m.group(1).replace("''", "'"), m.end()
    else:
        m = re.match(r'"((?:[^"\\]|\\.)*)"', v)
        if m:
            try:
                return json.loads('"%s"' % m.group(1), strict=False), m.end()
            except ValueError:
                raise YamlError("unsupported escape sequence in %s" % m.group(0)[:60], n)
    raise YamlError("unterminated quoted string (multi-line scalars are unsupported)", n)


def _check_plain(p, n, flow=False):
    c = p[0]
    if c in UNSUPPORTED:
        raise YamlError("unsupported construct: " + UNSUPPORTED[c], n)
    if c in ",]}" or (c in "-?:" and (len(p) == 1 or p[1] in " \t")):
        raise YamlError("unexpected indicator %r at start of value" % c, n)
    if ": " in p or ":\t" in p or p.endswith(":"):
        raise YamlError("unsupported construct: nested mapping on one line (quote the value)", n)
    if flow and re.search(r"[\[\]{}]", p):
        raise YamlError("unsupported construct: nested flow collection (quote wikilinks: \"[[note]]\")", n)
    if flow and re.search(r"[ \t]#", p):
        raise YamlError("comment inside a flow list", n)


def _resolve(p, n):
    if p in BOOLS:
        return BOOLS[p]
    if p in NULLS:
        return None
    if p in ("=", "<<"):  # YAML 1.1 value/merge keys; PyYAML's safe loader rejects them too
        raise YamlError("unsupported construct: %r (quote it)" % p, n)
    if YAML_INT_RE.match(p):
        if re.match(r"^[-+]?(?:0|[1-9][0-9_]*)$", p):
            return int(p.replace("_", ""))
        raise YamlError("unsupported number form %r (quote it)" % p, n)
    if YAML_FLOAT_RE.match(p):
        if re.match(r"^[-+]?[0-9][0-9_]*\.[0-9_]*(?:[eE][-+][0-9]+)?$", p):
            return float(p.replace("_", ""))
        raise YamlError("unsupported number form %r (quote it)" % p, n)
    return p


def _scalar(v, n):
    if v[0] in "\"'":
        value, end = _quoted(v, n)
        rest = v[end:].strip()
        if rest and not rest.startswith("#"):
            raise YamlError("unexpected text after quoted string: %r" % rest[:40], n)
        return value
    if v[0] == "[":
        return _flow(v, n)
    plain = re.split(r"[ \t]#", v, maxsplit=1)[0].rstrip()
    _check_plain(plain, n)
    return _resolve(plain, n)


def _flow(v, n):
    out, i = [], 1
    while True:
        while i < len(v) and v[i] in " \t":
            i += 1
        if i >= len(v):
            raise YamlError("unterminated flow list (multi-line flow lists are unsupported)", n)
        if v[i] == "]":
            break
        if v[i] in "\"'":
            value, j = _quoted(v[i:], n)
            i += j
        elif v[i] in "[{":
            raise YamlError("unsupported construct: nested flow collection (quote wikilinks: \"[[note]]\")", n)
        else:
            m = re.compile(r"[^,\]]*").match(v, i)
            p, i = m.group().rstrip(), m.end()
            if not p:
                raise YamlError("empty item in flow list", n)
            _check_plain(p, n, flow=True)
            value = _resolve(p, n)
        out.append(value)
        while i < len(v) and v[i] in " \t":
            i += 1
        if i < len(v) and v[i] == ",":
            i += 1
        elif i < len(v) and v[i] == "]":
            break
        else:
            raise YamlError("malformed flow list", n)
    rest = v[i + 1:].strip()
    if rest and not rest.startswith("#"):
        raise YamlError("unexpected text after flow list: %r" % rest[:40], n)
    return out


def load_frontmatter(fm_text):
    """Return parsed data. The subset is always enforced so a note valid on one machine is valid on all."""
    data = parse_yaml(fm_text, first_line=2)
    if yaml is not None:
        try:
            data = yaml.load(fm_text, Loader=_Loader)
        except Exception as e:  # PyYAML raises several error types
            mark = getattr(e, "problem_mark", None)
            raise YamlError("YAML error: %s" % str(e).splitlines()[0], mark.line + 2 if mark else 1)
    return data


# ---------------------------------------------------------------- schema

def _cells(row):
    row = row.strip()
    row = row[1:] if row.startswith("|") else row
    row = row[:-1] if row.endswith("|") and not row.endswith("\\|") else row
    return [c.replace("`", "").replace("\\|", "|").strip() for c in re.split(r"(?<!\\)\|", row)]


def _csv(s):
    return [x.strip() for x in s.split(",") if x.strip()]


def read_schema(root):
    path = os.path.join(root, "_system", "SCHEMA.md")
    try:
        with open(path, encoding="utf-8-sig") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise SchemaError("cannot read _system/SCHEMA.md: %s" % e)
    blocks, state, cur = {}, {}, None
    for line in text.split("\n"):
        m = H2_RE.match(line)
        if m:
            cur = m.group(1).strip()
            continue
        if cur in TABLES and state.get(cur) != "done":
            if line.strip().startswith("|"):
                state[cur] = "in"
                blocks.setdefault(cur, []).append(line)
            elif state.get(cur) == "in":
                state[cur] = "done"
    tables = {}
    for name, cols in TABLES.items():
        rows = blocks.get(name)
        if not rows or len(rows) < 2 or not re.match(r"^\|?\s*:?-", rows[1].strip()):
            raise SchemaError("SCHEMA.md has no table under '## %s'" % name)
        header = [h.lower() for h in _cells(rows[0])]
        missing = [c for c in cols if c not in header]
        if missing:
            raise SchemaError("table '## %s' lacks column(s): %s" % (name, ", ".join(missing)))
        tables[name] = [dict(zip(header, _cells(r) + [""] * len(header))) for r in rows[2:]]
    settings = {r["setting"]: r["value"] for r in tables["Settings"]}
    link_style = settings.get("link_style", "")
    if link_style not in ("wikilink", "path"):
        raise SchemaError("Settings link_style must be 'wikilink' or 'path', got %r" % link_style)
    types = {r["type"]: {"folder": r["folder"].strip("/"), "kinds": _csv(r["kinds"]), "statuses": r["statuses"]}
             for r in tables["Note types"] if r["type"]}
    return {
        "link_style": link_style,
        "types": types,
        "folders": {t["folder"] for t in types.values() if t["folder"]},
        "status_sets": {r["set"]: _csv(r["values"]) for r in tables["Status sets"]},
        "vocab": {r["field"]: _csv(r["values"]) for r in tables["Other vocabularies"]},
        "relations": {r["key"] for r in tables["Relations"] if r["key"]},
    }


# ---------------------------------------------------------------- helpers

def area_of(rel):
    if rel in ROOT_FILES:
        return "root"
    if not rel.endswith(".md") or "/" not in rel:
        return None
    top = rel.split("/", 1)[0]
    if top in ("wiki", "_system", "logs"):
        return top
    if top == "raw":
        return None if rel.startswith("raw/assets/") else "raw"
    return "template" if top == "_templates" else None


def mask_code(lines):
    """Blank fenced code blocks and inline code spans, keeping line numbers."""
    out, fence = [], None
    for line in lines:
        m = FENCE_RE.match(line)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not line.strip(" `~"):
                fence = None
            out.append("")
        elif m:
            fence = m.group(1)
            out.append("")
        else:
            out.append(INLINE_CODE_RE.sub(lambda mm: " " * len(mm.group()), line))
    return out


def key_line(fm, key, sub=None):
    """File line of a top-level key (or its sub-key); 1 when not found."""
    for i, s in enumerate(fm):
        if re.match(re.escape(key) + r"[ \t]*:", s):
            if sub:
                for j in range(i + 1, len(fm)):
                    if re.match(r"[^\s#-]", fm[j]):
                        break
                    if re.match(r"\s+(?:-\s+)?" + re.escape(sub) + r"[ \t]*:", fm[j]):
                        return j + 2
            return i + 2
    return 1


def strings(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, dict):
        for x in v.values():
            yield from strings(x)
    elif isinstance(v, list):
        for x in v:
            yield from strings(x)


def empty(v):
    return v is None or v == "" or v == [] or v == {}


def is_date(v):
    if isinstance(v, datetime.date) and not isinstance(v, datetime.datetime):
        return True
    if isinstance(v, str) and DATE_RE.match(v):
        try:
            datetime.date.fromisoformat(v)
            return True
        except ValueError:
            pass
    return False


def git(root, *args):
    try:
        r = subprocess.run(["git", "-C", root, "-c", "core.quotepath=off"] + list(args),
                           capture_output=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    return [x for x in r.stdout.decode("utf-8", "replace").split("\0") if x]


def tree_bytes(d):
    out = {}
    for dp, _, fns in os.walk(d):
        for fn in fns:
            p = os.path.join(dp, fn)
            with open(p, "rb") as f:
                out[os.path.relpath(p, d).replace(os.sep, "/")] = f.read()
    return out


# ---------------------------------------------------------------- validation

def validate(root):
    """Return (findings, files_checked). Raises SchemaError (C00)."""
    schema = read_schema(root)
    types, vocab = schema["types"], schema["vocab"]
    findings = []

    def add(check, path, line, msg, severity="error"):
        findings.append({"check": check, "severity": severity, "path": path, "line": line, "message": msg})

    files, dirs = set(), set()
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(d for d in dns if d not in SKIP_DIRS)
        rel = os.path.relpath(dp, root).replace(os.sep, "/")
        rel = "" if rel == "." else rel + "/"
        dirs.update(rel + d for d in dns)
        files.update(rel + f for f in fns)
    stems = defaultdict(list)
    for p in files:
        name = p.rsplit("/", 1)[-1]
        stems[name[:-3] if name.endswith(".md") else name].append(p)

    def link_error(target):
        t = target.split("|", 1)[0].split("#", 1)[0].strip().rstrip("\\").strip()
        if not t:
            return None
        if "/" in t:
            return None if t in files or t + ".md" in files else "link [[%s]] does not resolve to a vault path" % target
        hits = stems.get(t[:-3] if t.endswith(".md") else t, [])
        if len(hits) == 1:
            return None
        if not hits:
            return "dangling link [[%s]]" % target
        return "ambiguous link [[%s]] matches %s" % (target, ", ".join(sorted(hits)))

    def path_exists(p):
        return p in files or p in dirs

    ids = defaultdict(list)
    checked = 0
    for rel in sorted(files):
        area = area_of(rel)
        if area is None:
            continue
        checked += 1
        try:
            with open(os.path.join(root, rel), encoding="utf-8-sig") as f:
                text = f.read()
        except (OSError, UnicodeDecodeError) as e:
            add("C20" if area == "template" else "C01", rel, None, "cannot read file as UTF-8: %s" % e)
            continue
        lines = text.split("\n")
        fm, body_start, data = [], 0, {}
        if area != "root":
            parse_check = "C20" if area == "template" else "C01"
            if not lines or lines[0].rstrip() != "---":
                add(parse_check, rel, 1, "no frontmatter: the file must start with '---'")
                continue
            end = next((j for j in range(1, len(lines)) if lines[j].rstrip() == "---"), None)
            if end is None:
                add(parse_check, rel, 1, "frontmatter is not closed by '---'")
                continue
            fm, body_start = lines[1:end], end + 1
            try:
                data = load_frontmatter("\n".join(fm))
            except YamlError as e:
                add(parse_check, rel, e.line, "frontmatter does not parse: %s" % e)
                continue
            data = {} if data is None else data
            if not isinstance(data, dict):
                add(parse_check, rel, 2, "frontmatter is not a mapping")
                continue
            if area == "template":
                continue
        body = mask_code(lines[body_start:])
        note = area in ("wiki", "_system", "logs")

        # C02 required keys
        req = RAW_REQUIRED if area == "raw" else REQUIRED if note else []
        missing = [k for k in req if empty(data.get(k))]
        if missing:
            add("C02", rel, 2, "missing or empty required key(s): %s" % ", ".join(missing))

        # C08 id format; uniqueness after the loop
        if area != "root" and not empty(data.get("id")):
            ident = str(data["id"])
            if UUID_RE.match(ident):
                ids[ident.lower()].append((rel, key_line(fm, "id")))
            else:
                add("C08", rel, key_line(fm, "id"), "id %r is not a UUID v4" % ident)

        # C09 placeholders: frontmatter fully; body outside code (raw bodies are captured content)
        for i, s in enumerate(fm):
            for m in PLACEHOLDER_RE.finditer(s):
                add("C09", rel, i + 2, "leftover placeholder %s" % m.group())
        if area != "raw":
            for i, s in enumerate(body):
                for m in PLACEHOLDER_RE.finditer(s):
                    add("C09", rel, body_start + i + 1, "leftover placeholder %s" % m.group())

        # C07 vocabularies (source.kind applies to raw files too)
        src = data.get("source") if isinstance(data.get("source"), dict) else {}
        for field, value, line in (("priority", data.get("priority"), key_line(fm, "priority")),
                                   ("confidence", data.get("confidence"), key_line(fm, "confidence")),
                                   ("source.kind", src.get("kind"), key_line(fm, "source", "kind"))):
            if area != "root" and field in vocab and not empty(value) and str(value) not in vocab[field]:
                add("C07", rel, line, "%s %r is not one of: %s" % (field, value, ", ".join(vocab[field])))

        # C12 provenance paths
        raw_file = src.get("raw_file")
        if isinstance(raw_file, str) and raw_file.strip():
            rf = raw_file.strip()
            wl = WIKILINK_RE.fullmatch(rf)
            if (link_error(wl.group(1)) if wl else not path_exists(rf)):
                add("C12", rel, key_line(fm, "source", "raw_file"), "source.raw_file %r does not exist" % rf)
        att = data.get("attachments")
        for a in (att if isinstance(att, list) else [att] if att else []):
            p = a.get("path") if isinstance(a, dict) else a
            if isinstance(p, str) and p.strip() and not path_exists(p.strip()):
                add("C12", rel, key_line(fm, "attachments"), "attachment %r does not exist" % p)

        # C16 absolute host paths outside code (raw bodies are captured content)
        for i, s in enumerate(fm + ([] if area == "raw" else body)):
            if ABSPATH_RE.search(s):
                line = i + 2 if i < len(fm) else body_start + (i - len(fm)) + 1
                add("C16", rel, line, "absolute host path (machine-local): %s" % s.strip()[:80], "warning")

        # C10 links: body (not raw captures) and frontmatter values
        if area != "raw":
            for i, s in enumerate(body):
                line = body_start + i + 1
                for m in WIKILINK_RE.finditer(s):
                    err = link_error(m.group(1))
                    if err:
                        add("C10", rel, line, err)
                for m in MDLINK_RE.finditer(s):
                    t = m.group(1).strip("<>").strip()
                    if not t or t.startswith("#") or t.startswith("//") or re.match(r"[A-Za-z][A-Za-z0-9+.-]*:", t):
                        continue
                    t = unquote(t.split("#", 1)[0].split("?", 1)[0])
                    target = posixpath.normpath(t.lstrip("/") if t.startswith("/")
                                                else posixpath.join(posixpath.dirname(rel), t))
                    if target == ".." or target.startswith("../"):
                        add("C10", rel, line, "link (%s) points outside the vault" % m.group(1))
                    elif target != "." and not path_exists(target):
                        add("C10", rel, line, "broken link (%s)" % m.group(1))
        for key, value in data.items():
            for s in strings(value):
                for m in WIKILINK_RE.finditer(s):
                    err = link_error(m.group(1))
                    if err:
                        add("C10", rel, key_line(fm, str(key)), err)

        relations = data.get("relations")
        if note and schema["link_style"] == "path" and isinstance(relations, dict):
            for key, value in relations.items():
                for s in strings(value):
                    if "[[" not in s and not path_exists(s.strip()):
                        add("C10", rel, key_line(fm, "relations", str(key)),
                            "relation %s: %r is not an existing vault-relative path" % (key, s))

        if area == "raw":
            # C15 processing_status agrees with folder
            ps = data.get("processing_status")
            if not empty(ps):
                ps = str(ps)
                allowed = ({"processed"} if rel.startswith("raw/processed/") else
                           {"promoted"} if rel.startswith("raw/promoted/") else
                           {"raw-captured", "partial", "failed"})
                line = key_line(fm, "processing_status")
                if "processing_status" in vocab and ps not in vocab["processing_status"]:
                    add("C15", rel, line, "processing_status %r is not one of: %s"
                        % (ps, ", ".join(vocab["processing_status"])))
                elif ps not in allowed:
                    add("C15", rel, line, "processing_status %r does not match folder %s (expected %s)"
                        % (ps, rel.rsplit("/", 1)[0] + "/", " | ".join(sorted(allowed))))
            continue
        if not note:
            continue

        # C03 type, C04 folder, C05 kind, C06 status
        t = data.get("type")
        ttype = None
        if not empty(t):
            if str(t) not in types:
                add("C03", rel, key_line(fm, "type"), "type %r is not declared in SCHEMA Note types" % t)
            elif area == "logs" and str(t) != "log":
                add("C03", rel, key_line(fm, "type"), "files in logs/ must have type: log")
            else:
                ttype = types[str(t)]
        if ttype and area == "wiki":
            parts = rel.split("/")
            if not ttype["folder"]:
                add("C04", rel, key_line(fm, "type"), "type %r has no wiki folder" % t)
            elif len(parts) < 3 or parts[1] != ttype["folder"]:
                add("C04", rel, key_line(fm, "type"), "type %r belongs in wiki/%s/" % (t, ttype["folder"]))
        kind = data.get("kind")
        if ttype and not empty(kind) and str(kind) not in ttype["kinds"]:
            add("C05", rel, key_line(fm, "kind"), "kind %r is not one of the %s kinds: %s"
                % (kind, t, ", ".join(ttype["kinds"]) or "(none)"))
        set_name = "log" if area == "logs" else ttype["statuses"] if ttype else None
        status = data.get("status")
        if set_name and not empty(status) and str(status) not in schema["status_sets"].get(set_name, []):
            add("C06", rel, key_line(fm, "status"), "status %r is not in status set %r (%s)"
                % (status, set_name, ", ".join(schema["status_sets"].get(set_name, []))))

        # C11 relation keys
        if not empty(relations):
            if not isinstance(relations, dict):
                add("C11", rel, key_line(fm, "relations"), "relations must be a mapping")
            else:
                for key in relations:
                    if str(key) not in schema["relations"]:
                        add("C11", rel, key_line(fm, "relations", str(key)),
                            "relation key %r is not in SCHEMA Relations" % key)

        # C13 no Relations heading (SCHEMA.md defines the Relations table itself)
        h2 = []
        for i, s in enumerate(body):
            line = body_start + i + 1
            if rel != "_system/SCHEMA.md" and re.match(r"^#{1,6}[ \t]+relations[ \t#]*$", s.strip(), re.I):
                add("C13", rel, line, "relations belong in frontmatter, not a body heading")
            m = H2_RE.match(s)
            if m:
                h2.append((line, m.group(1).strip()))

        # C14 Timeline is the last H2
        if area != "logs":
            if not any(title == "Timeline" for _, title in h2):
                add("C14", rel, None, "missing '## Timeline' section")
            elif h2[-1][1] != "Timeline":
                add("C14", rel, h2[-1][0], "'## %s' comes after '## Timeline'; Timeline must be the last H2" % h2[-1][1])

        # C17 dates
        for k in ("created", "updated"):
            if not empty(data.get(k)) and not is_date(data[k]):
                add("C17", rel, key_line(fm, k), "%s %r is not a YYYY-MM-DD date" % (k, data[k]))

    for ident, where in ids.items():
        if len(where) > 1:
            for rel, line in where:
                others = ", ".join(p for p, _ in where if p != rel)
                add("C08", rel, line, "id %s is also used by %s" % (ident, others))

    # C18 wiki folders are declared
    wiki = os.path.join(root, "wiki")
    if os.path.isdir(wiki):
        for d in sorted(os.listdir(wiki)):
            if d not in SKIP_DIRS and os.path.isdir(os.path.join(wiki, d)) and d not in schema["folders"]:
                add("C18", "wiki/" + d, None, "wiki/%s/ is not a declared folder in SCHEMA Note types" % d)

    # C19 skill mirrors
    src = os.path.join(root, ".agents", "skills")
    for mirror in (".claude/skills", ".cursor/skills"):
        link = os.path.join(root, *mirror.split("/"))
        if os.path.islink(link):
            if not os.path.isdir(src) or os.path.realpath(link) != os.path.realpath(src):
                add("C19", mirror, None, "symlink does not resolve to .agents/skills")
        elif os.path.isfile(link):
            add("C19", mirror, None, "skill link checked out as a file; recreate the link or copy")
        elif os.path.isdir(link):
            a = {d for d in os.listdir(src) if os.path.isdir(os.path.join(src, d))} if os.path.isdir(src) else set()
            c = {d for d in os.listdir(link) if os.path.isdir(os.path.join(link, d))}
            for s in sorted(a - c):
                add("C19", mirror, None, "skill %r is missing (present in .agents/skills)" % s)
            for s in sorted(c - a):
                add("C19", mirror + "/" + s, None, "skill %r has no .agents/skills counterpart" % s)
            for s in sorted(a & c):
                if tree_bytes(os.path.join(src, s)) != tree_bytes(os.path.join(link, s)):
                    add("C19", mirror + "/" + s, None, "skill %r differs from .agents/skills/%s" % (s, s))

    # C16 tracked machine-local settings
    for p in git(root, "ls-files", "-z") or []:
        if p.rsplit("/", 1)[-1] == "settings.local.json":
            add("C16", p, None, "machine-local file is tracked by git", "warning")

    findings.sort(key=lambda f: (f["path"], f["line"] or 0, f["check"], f["message"]))
    return findings, checked


# ---------------------------------------------------------------- CLI

def changed_paths(root):
    diff = git(root, "diff", "--name-only", "--relative", "-z", "HEAD")
    untracked = git(root, "ls-files", "--others", "--exclude-standard", "-z")
    if diff is None or untracked is None:
        return None
    return set(diff) | set(untracked)


def emit(findings, as_json, checked=None):
    if as_json:
        print(json.dumps(findings, indent=2, ensure_ascii=False))
        return
    by_path = defaultdict(list)
    for f in findings:
        by_path[f["path"]].append(f)
    for path in sorted(by_path):
        print(path)
        for f in by_path[path]:
            print("  %s: %s %s: %s" % (f["line"] if f["line"] else "-", f["check"], f["severity"], f["message"]))
    sev = Counter(f["severity"] for f in findings)
    per_check = Counter(f["check"] for f in findings)
    detail = " (%s)" % ", ".join("%s: %d" % kv for kv in sorted(per_check.items())) if per_check else ""
    scope = " in %d files" % checked if checked is not None else ""
    print("Summary: %d errors, %d warnings%s%s" % (sev["error"], sev["warning"], scope, detail))


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")  # e.g. Windows consoles that cannot print every character
    default_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap = argparse.ArgumentParser(description="Validate this knowledge vault against _system/SCHEMA.md.")
    ap.add_argument("--root", default=default_root, help="vault root (default: two directories above this script)")
    ap.add_argument("--changed", action="store_true", help="report only files changed since HEAD plus untracked files")
    ap.add_argument("--json", action="store_true", help="print findings as a JSON list")
    ap.add_argument("--strict", action="store_true", help="exit 1 on warnings too")
    args = ap.parse_args(argv)
    root = os.path.abspath(args.root)
    if not os.path.isdir(root):
        print("error: --root %s is not a directory" % root, file=sys.stderr)
        return 2
    try:
        findings, checked = validate(root)
    except SchemaError as e:
        emit([{"check": "C00", "severity": "error", "path": "_system/SCHEMA.md", "line": None, "message": str(e)}],
             args.json)
        return 2
    if args.changed:
        changed = changed_paths(root)
        if changed is None:
            print("warning: --changed needs a git repository with a commit; checking all files", file=sys.stderr)
        else:
            parents = {c.rsplit("/", i)[0] for c in changed for i in range(1, c.count("/") + 1)}
            findings = [f for f in findings if f["path"] in changed or f["path"] in parents]
    emit(findings, args.json, checked)
    errors = sum(f["severity"] == "error" for f in findings)
    warnings = len(findings) - errors
    return 1 if errors or (args.strict and warnings) else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception:
        traceback.print_exc()
        print("internal error: please report it with the traceback above", file=sys.stderr)
        sys.exit(2)
