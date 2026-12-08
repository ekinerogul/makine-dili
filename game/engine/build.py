#!/usr/bin/env python3
"""C: The Machine's Language — Season 1 game builder.

Validates the episode data and embeds it into the engine template, producing a
single self-contained HTML file.

Usage:
  python3 build.py                        # English UI + ../content/en/episode*.json -> index.html
  python3 build.py --lang tr              # Turkish UI + ../content/tr/ data
  python3 build.py --lang en --data tr    # English UI with Turkish data (testing a translation in progress)
  python3 build.py --gcc                  # also try compiling every snippet that contains 'main' with gcc
  python3 build.py --force                # write index.html even if validation finds errors
  python3 build.py -o path.html           # output path
  python3 build.py --validate-only        # validate without writing anything

Exit code: 1 if there are errors, otherwise 0. Warnings do not affect it.

Note: the JSON data keys (sahneler, bulmaca, satirlar, ...) are part of the data
format and are documented in design/game_schema.md.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys
import tempfile

ENGINE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(os.path.dirname(ENGINE), "content")
TEMPLATES = {"tr": os.path.join(ENGINE, "template.tr.html"), "en": os.path.join(ENGINE, "template.en.html")}
PLACEHOLDER = "/*__BOLUMLER__*/[]"

LOCATIONS = {"deniz-oda", "ekran-ici", "kiyi-feneri", "sis", "arsiv", "liman", "gumruk",
             "tercume", "dokumhane", "rihtim", "main-kapisi", "bellek-sokagi", "carsi", "islemci"}
SPEAKERS = {"anlatici", "arsivci", "deniz", "bayt", "kazim", "dilek", "riza", "saat", "kapi", "sis"}
EMOTIONS = {"notr", "sevinc", "saskin", "kizgin", "dusunceli", "gergin"}
PUZZLE_TYPES = {"coktan", "bit", "sirala", "bosluk", "hata", "eslestir", "cikti"}
BANNED_PHRASES = {
    "tr": ["kolay", "basit", "sadece", "herkes bilir", "Yanlış!", "Maalesef"],
    "en": ["easy", "simple", "just", "obviously", "everyone knows", "Wrong!", "Unfortunately"],
}
BANNED = BANNED_PHRASES["en"]
BITS_RE = re.compile(r"^[01]{8}$")


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def error(self, where, msg):
        self.errors.append(f"{where}: {msg}")

    def warn(self, where, msg):
        self.warnings.append(f"{where}: {msg}")


def check_tone(r, where, text):
    if not isinstance(text, str):
        return
    low = text.lower()
    for phrase in BANNED:
        pl = phrase.lower()
        end = r"(?![a-z])" if phrase[-1].isalpha() and BANNED is BANNED_PHRASES["en"] else ""
        if re.search(r"(?<![a-zçğıöşü])" + re.escape(pl) + end, low):
            r.warn(where, f"tone: banned phrase '{phrase}'")
    if "!!" in text:
        r.warn(where, "tone: repeated exclamation marks")


def validate_lines(r, where, lines, may_be_empty=False):
    if not isinstance(lines, list):
        r.error(where, "line list must be an array")
        return
    if not lines and not may_be_empty:
        r.error(where, "line list is empty")
    for i, line in enumerate(lines):
        lw = f"{where}[{i}]"
        if not isinstance(line, dict):
            r.error(lw, "line must be an object")
            continue
        k = line.get("k")
        if k not in SPEAKERS:
            r.error(lw, f"invalid speaker k={k!r}")
        m = line.get("m")
        if not isinstance(m, str) or not m.strip():
            r.error(lw, "m (text) is empty or missing")
        else:
            check_tone(r, lw, m)
            if len(m) > 360:
                r.warn(lw, f"long line ({len(m)} characters); consider splitting it")
        if "d" in line and line["d"] is not None and line["d"] not in EMOTIONS:
            r.error(lw, f"invalid emotion d={line['d']!r}")
        if "bit" in line and line["bit"] is not None:
            if k != "bayt":
                r.error(lw, "the bit field is only for Byte (bayt)")
            if not isinstance(line["bit"], str) or not BITS_RE.match(line["bit"]):
                r.error(lw, f"bit must be 8 characters of 0/1: {line['bit']!r}")
        unknown = set(line) - {"k", "m", "d", "bit"}
        if unknown:
            r.warn(lw, f"unknown field(s): {sorted(unknown)}")


def option_index(r, where, p, field="dogru", options="secenekler"):
    opts = p.get(options)
    if not isinstance(opts, list) or len(opts) < 2:
        r.error(where, f"{options} must be an array with at least 2 items")
        return None
    for i, o in enumerate(opts):
        if not isinstance(o, str) or not o.strip():
            r.error(where, f"{options}[{i}] is empty")
    idx = p.get(field)
    if not isinstance(idx, int) or not (0 <= idx < len(opts)):
        r.error(where, f"{field} is not a valid index: {idx!r}")
        return None
    if len(set(opts)) != len(opts):
        r.error(where, f"{options} contains duplicate options")
    return idx


def validate_puzzle(r, where, p):
    if not isinstance(p, dict):
        r.error(where, "puzzle must be an object")
        return None
    kind = p.get("tur")
    if kind not in PUZZLE_TYPES:
        r.error(where, f"invalid puzzle type {kind!r}")
        return None
    for field in ("soru", "ipucu", "aciklama", "kitapRef"):
        if not isinstance(p.get(field), str) or not p.get(field).strip():
            r.error(where, f"puzzle.{field} is missing")
    for field in ("soru", "ipucu", "aciklama"):
        check_tone(r, f"{where}.{field}", p.get(field))
    validate_lines(r, f"{where}.basari", p.get("basari", []), may_be_empty=True)
    if not p.get("basari"):
        r.warn(where, "no success lines (basari)")

    if kind in ("coktan", "cikti"):
        correct = option_index(r, where, p)
        if kind == "cikti" and not isinstance(p.get("kod"), str):
            r.error(where, "an output (cikti) puzzle needs code")
        wrong = p.get("yanlisTepki")
        if wrong is not None:
            if not isinstance(wrong, dict):
                r.error(where, "yanlisTepki must be an object")
            else:
                for key, lines in wrong.items():
                    if not key.isdigit() or int(key) >= len(p.get("secenekler", [])):
                        r.error(where, f"invalid yanlisTepki key: {key!r}")
                    elif correct is not None and int(key) == correct:
                        r.error(where, "yanlisTepki is attached to the correct option")
                    validate_lines(r, f"{where}.yanlisTepki.{key}", lines)
    elif kind == "bit":
        start, target = p.get("baslangic"), p.get("hedef")
        for name, v in (("baslangic", start), ("hedef", target)):
            if not isinstance(v, str) or not BITS_RE.match(v):
                r.error(where, f"{name} must be 8 characters of 0/1: {v!r}")
        if start == target:
            r.error(where, "start and target are the same")
        if isinstance(target, str) and BITS_RE.match(target) and target in (p.get("soru") or ""):
            r.warn(where, "the question gives away the target pattern (state it as a number/character)")
    elif kind == "sirala":
        items = p.get("ogeler")
        if not isinstance(items, list) or not (3 <= len(items) <= 6):
            r.error(where, "ogeler must be an array of 3–6 items")
        elif len(set(items)) != len(items):
            r.error(where, "ogeler contains duplicates")
    elif kind == "bosluk":
        code, accepted = p.get("kod"), p.get("kabul")
        if not isinstance(code, str):
            r.error(where, "a fill-in-the-blank (bosluk) puzzle needs code")
        elif not isinstance(accepted, list) or not all(isinstance(a, list) and a and all(isinstance(x, str) for x in a) for a in accepted):
            r.error(where, "kabul must be an array of arrays: [[\"int\"], [\";\"]]")
        elif code.count("___") != len(accepted):
            r.error(where, f"number of ___ in the code ({code.count('___')}) does not match kabul ({len(accepted)})")
    elif kind == "hata":
        code = p.get("kod")
        if not isinstance(code, str):
            r.error(where, "a find-the-bug (hata) puzzle needs code")
        else:
            n = len(code.split("\n"))
            line_no = p.get("hataSatiri")
            if not isinstance(line_no, int) or not (1 <= line_no <= n):
                r.error(where, f"hataSatiri must be between 1 and {n}: {line_no!r}")
            elif not code.split("\n")[line_no - 1].strip():
                r.error(where, "hataSatiri points at an empty line")
        option_index(r, where, p)
    elif kind == "eslestir":
        pairs = p.get("ciftler")
        if not isinstance(pairs, list) or not (3 <= len(pairs) <= 5) or not all(isinstance(x, list) and len(x) == 2 for x in pairs):
            r.error(where, "ciftler must be 3–5 [left, right] pairs")
        else:
            left = [x[0] for x in pairs]
            right = [x[1] for x in pairs]
            if len(set(left)) != len(left) or len(set(right)) != len(right):
                r.error(where, "match (eslestir): left or right items repeat")
    return kind


def validate_episode(r, ep, path):
    name = os.path.basename(path)
    if not isinstance(ep, dict):
        r.error(name, "root must be an object")
        return
    for field, typ in (("no", int), ("ad", str), ("ozet", str), ("baslangic", str),
                       ("sahneler", list), ("akilda", list), ("fragman", str), ("kitap", list)):
        if not isinstance(ep.get(field), typ):
            r.error(name, f"required field missing or of the wrong type: {field}")
    no = ep.get("no")
    if isinstance(no, int) and not (1 <= no <= 6):
        r.error(name, f"no must be 1..6: {no}")
    scenes = ep.get("sahneler") or []
    ids = {}
    for i, s in enumerate(scenes):
        sid = s.get("id") if isinstance(s, dict) else None
        if not isinstance(sid, str):
            r.error(name, f"sahneler[{i}] has no id")
            continue
        if sid in ids:
            r.error(name, f"duplicate scene id: {sid}")
        ids[sid] = s
    if ep.get("baslangic") not in ids:
        r.error(name, f"baslangic points at a scene that does not exist: {ep.get('baslangic')!r}")

    kinds = []
    has_bit_or_output = False
    endings = []
    for sid, s in ids.items():
        where = f"{name}:{sid}"
        if s.get("yer") not in LOCATIONS:
            r.error(where, f"invalid location {s.get('yer')!r}")
        if not isinstance(s.get("baslik"), str) or not s["baslik"].strip():
            r.error(where, "baslik (title) is missing")
        if not isinstance(s.get("kitapRef"), str):
            r.warn(where, "no kitapRef (topic reference)")
        validate_lines(r, f"{where}.satirlar", s.get("satirlar"))
        n = len(s.get("satirlar") or [])
        if n and not (4 <= n <= 14):
            r.warn(where, f"{n} lines (recommended 4–14)")
        if s.get("kod") is not None and not isinstance(s.get("kod"), str):
            r.error(where, "kod must be a string or null")
        choice = s.get("secim")
        if choice is not None:
            if not isinstance(choice, dict) or not isinstance(choice.get("secenekler"), list) or len(choice["secenekler"]) < 2:
                r.error(where, "secim.secenekler must have at least 2 items")
            else:
                for j, opt in enumerate(choice["secenekler"]):
                    if not isinstance(opt.get("m"), str):
                        r.error(where, f"secim.secenekler[{j}].m is missing")
                    validate_lines(r, f"{where}.secim[{j}].tepki", opt.get("tepki", []), may_be_empty=True)
                    goto = opt.get("git")
                    if goto is not None and goto not in ids:
                        r.error(where, f"secim git points at a scene that does not exist: {goto!r}")
        p = s.get("bulmaca")
        if p is not None:
            kind = validate_puzzle(r, f"{where}.bulmaca", p)
            if kind:
                kinds.append(kind)
                has_bit_or_output = has_bit_or_output or kind in ("bit", "cikti")
        nxt = s.get("sonraki", "__missing__")
        if nxt == "__missing__":
            r.error(where, "no sonraki field (it must be null in the last scene)")
        elif nxt is None:
            endings.append(sid)
        elif nxt not in ids:
            r.error(where, f"sonraki points at a scene that does not exist: {nxt!r}")
        unknown = set(s) - {"id", "yer", "baslik", "kitapRef", "satirlar", "kod", "secim", "bulmaca", "sonraki"}
        if unknown:
            r.warn(where, f"unknown field(s): {sorted(unknown)}")
    if not endings:
        r.error(name, "no scene leads to the ending (sonraki: null)")
    elif len(endings) > 1:
        r.warn(name, f"more than one final scene: {endings}")

    # reachability
    seen, stack = set(), [ep.get("baslangic")]
    while stack:
        x = stack.pop()
        if x not in ids or x in seen:
            continue
        seen.add(x)
        s = ids[x]
        if s.get("sonraki"):
            stack.append(s["sonraki"])
        if isinstance(s.get("secim"), dict):
            for opt in s["secim"].get("secenekler", []):
                if isinstance(opt, dict) and opt.get("git"):
                    stack.append(opt["git"])
    unreachable = [x for x in ids if x not in seen]
    if unreachable:
        r.error(name, f"scenes unreachable from the start: {unreachable}")
    # endless loop: can the ending be reached?
    if endings and not any(e in seen for e in endings):
        r.error(name, "the ending cannot be reached from the start")

    if not (4 <= len(kinds) <= 6):
        r.warn(name, f"{len(kinds)} puzzles (schema: 4–6)")
    if len(set(kinds)) < 3:
        r.warn(name, f"at least 3 different puzzle types recommended (currently {sorted(set(kinds))})")
    if not has_bit_or_output:
        r.warn(name, "the episode has no bit or output (cikti) puzzle")
    remember = ep.get("akilda") or []
    if not (3 <= len(remember) <= 6):
        r.warn(name, f"{len(remember)} 'remember this' items (recommended 3–6)")


TERMINAL_RE = re.compile(r"^(\$ |/usr/bin/ld|collect2|[\w./-]+\.(c|o|h|s):|In file included|[\w./-]+: In function)")


def c_part(code):
    """For panels that mix code and terminal output, return only the C part."""
    lines = []
    for line in code.split("\n"):
        if TERMINAL_RE.match(line):
            break
        lines.append(line)
    return "\n".join(lines).strip()


def try_gcc(r, ep, name):
    snippets = []
    for s in ep.get("sahneler", []):
        if isinstance(s.get("kod"), str):
            snippets.append((s["id"], s["kod"]))
        p = s.get("bulmaca") or {}
        if p.get("tur") in ("cikti", "hata") and isinstance(p.get("kod"), str):
            snippets.append((s["id"] + "." + p["tur"], p["kod"]))
        if p.get("tur") == "bosluk" and isinstance(p.get("kod"), str) and p.get("kabul"):
            k = p["kod"]
            for answer in p["kabul"]:
                k = k.replace("___", answer[0], 1)
            snippets.append((s["id"] + ".bosluk", k))
    with tempfile.TemporaryDirectory() as td:
        for label, full in snippets:
            code = c_part(full)
            # if the panel also shows a compiler error, the code is expected not to compile
            if "error:" in full[len(code):] and not label.endswith(".hata"):
                label += ".hata"
            if "main" not in code:
                continue
            path = os.path.join(td, "x.c")
            with open(path, "w", encoding="utf-8") as f:
                f.write(code + "\n")
            proc = subprocess.run(["gcc", "-std=c17", "-Wall", "-Wextra", "-c", path, "-o", os.path.join(td, "x.o")],
                                  capture_output=True, text=True)
            expect_error = label.endswith(".hata")
            if proc.returncode != 0 and not expect_error:
                r.error(f"{name}:{label}", "gcc could not compile it:\n" + proc.stderr.strip())
            elif proc.returncode == 0 and expect_error:
                r.warn(f"{name}:{label}", "code that should show an error compiles cleanly with gcc (may be a logic error; check it)")
            elif proc.stderr.strip() and not expect_error:
                r.warn(f"{name}:{label}", "gcc warning (fine if intentional):\n" + proc.stderr.strip())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gcc", action="store_true", help="try compiling the code with gcc")
    ap.add_argument("--force", action="store_true", help="write even if there are errors")
    ap.add_argument("--validate-only", action="store_true", help="validate without writing")
    ap.add_argument("-o", "--output", default=os.path.join(ENGINE, "index.html"))
    ap.add_argument("--lang", choices=sorted(TEMPLATES), default="en", help="UI language (template + tone check)")
    ap.add_argument("--data", choices=sorted(TEMPLATES), default=None, help="language of the data folder (default: --lang)")
    a = ap.parse_args()
    global BANNED
    data_lang = a.data or a.lang
    BANNED = BANNED_PHRASES[data_lang]
    template_path = TEMPLATES[a.lang]
    print(f"Language: UI={a.lang}, data={data_lang}")

    files = sorted(glob.glob(os.path.join(CONTENT, data_lang, "episode*.json")))
    r = Report()
    episodes = []
    for path in files:
        try:
            with open(path, encoding="utf-8") as f:
                ep = json.load(f)
        except Exception as e:  # noqa
            r.error(os.path.basename(path), f"could not read JSON: {e}")
            continue
        validate_episode(r, ep, path)
        if a.gcc:
            try_gcc(r, ep, os.path.basename(path))
        episodes.append(ep)
    episodes.sort(key=lambda e: e.get("no", 99) if isinstance(e.get("no"), int) else 99)
    numbers = [e.get("no") for e in episodes]
    if len(set(numbers)) != len(numbers):
        r.error("build", f"several episodes with the same number: {numbers}")
    if not episodes:
        r.error("build", "no episodes found")

    print(f"Episodes: {', '.join(str(n) for n in numbers) or '-'}  ({len(files)} files)")
    for w in r.warnings:
        print("WARNING  " + w)
    for e in r.errors:
        print("ERROR    " + e)
    print(f"{len(r.errors)} errors, {len(r.warnings)} warnings")

    if a.validate_only:
        return 1 if r.errors else 0
    if r.errors and not a.force:
        print("index.html was not written (use --force to write it anyway).")
        return 1

    with open(template_path, encoding="utf-8") as f:
        template = f.read()
    if PLACEHOLDER not in template:
        print("ERROR    placeholder not found in the template: " + PLACEHOLDER)
        return 1
    data = json.dumps(episodes, ensure_ascii=False, separators=(",", ":"))
    data = data.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    html = template.replace(PLACEHOLDER, data, 1)
    with open(a.output, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Written: {a.output} ({len(html.encode('utf-8')) // 1024} KB)")
    return 1 if r.errors else 0


if __name__ == "__main__":
    sys.exit(main())
