"""Keep a module's instruments as they are, so its tab still shows them after they change.

Before you change a module's instruments (or give it its first), and before you add the panel for
the new version, commit, then run:

    python3 tools/keep.py MODULE [MODULE ...]

It saves the committed index.html as versions/<commit>.html, with a little script added that,
opened as versions/<commit>.html?m=MODULE, shows that module's instruments alone and tells the
page holding it how tall they are. In the KEPT_DEMOS table in index.html it then points the
module's newest version at that page, and every older version of it that has no entry yet: a
version with no entry is one whose instruments were still the live ones, so they are the same.
A module with no instrument gets [null, version] entries and no page.

    --at REV   keep the page as it was at REV instead of HEAD (to repair a late run)
    --force    keep it even though the module's instrument markup changed after the version
               below the newest was last the newest, and that version was never kept (such a
               late run is refused, naming the commit to keep instead; an instrument change
               committed before the new panel looks like a fix and is not caught)
"""
import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BEGIN, END = "/* KEPT-DEMOS:BEGIN */", "/* KEPT-DEMOS:END */"

# Added at the end of a kept page. Opened with ?m=MODULE it hides everything but that module's
# instruments (the outermost elements with class inst in <section id=MODULE>), posts their height
# to the page that holds it, and hands it the links inside them that point into the page; with no
# ?m= the kept page reads as the whole field guide did.
KEPT_SCRIPT = """<script>/* kept page: ?m=MODULE shows that module's instruments alone (tools/keep.py) */
(function () {
  var m = new URLSearchParams(location.search).get("m");
  if (!m) return;
  function tell(msg) {
    msg.keptDemo = m;
    var local = location.protocol === "file:" || location.origin === "null";
    if (parent !== window) parent.postMessage(msg, local ? "*" : location.origin);
  }
  function only() {
    var sec = document.getElementById(m);
    var keep = sec ? Array.prototype.slice.call(sec.querySelectorAll(".inst")) : [];
    keep = keep.filter(function (k) { return !keep.some(function (o) { return o !== k && o.contains(k); }); });
    if (!keep.length) { document.documentElement.style.display = "none"; tell({ none: true }); return; }
    var path = new Set();
    keep.forEach(function (k) { for (var e = k.parentElement; e; e = e.parentElement) path.add(e); });
    path.forEach(function (p) {
      Array.prototype.forEach.call(p.children, function (c) {
        if (path.has(c) || keep.indexOf(c) >= 0 || /^(SCRIPT|STYLE|HEAD|LINK|META|TITLE)$/.test(c.tagName)) return;
        c.style.setProperty("display", "none", "important");
      });
      if (p === document.documentElement) return;
      ["margin", "padding"].forEach(function (k) { p.style.setProperty(k, "0", "important"); });
      p.style.setProperty("display", "block", "important");
      p.style.setProperty("max-width", "none", "important");
      p.style.setProperty("position", "static", "important");
    });
    keep.forEach(function (k, i) { k.style.marginTop = i ? "12px" : "0"; });
    if (parent !== window) document.documentElement.style.setProperty("overflow", "hidden", "important");
    // The page's width rules (its layout breakpoints) follow the holding page's width, not the
    // frame's, so the instruments are laid out as the live ones are (not possible from file://).
    var rules = [];
    try {
      var pm = parent !== window && parent.matchMedia.bind(parent);
      if (pm) Array.prototype.forEach.call(document.styleSheets, function (sh) {
        try {
          Array.prototype.forEach.call(sh.cssRules, function (r) {
            if (r.media && /width/.test(r.media.mediaText)) rules.push([r, r.media.mediaText]);
          });
        } catch (e) { /* a sheet from another origin */ }
      });
    } catch (e) { rules = []; }
    function follow() {
      rules.forEach(function (x) {
        var want = pm(x[1]).matches ? "all" : "not all";
        if (x[0].media.mediaText !== want) x[0].media.mediaText = want;
      });
    }
    if (rules.length) { follow(); addEventListener("resize", follow); }  // the frame resizes as the page does
    keep.forEach(function (k) {
      k.addEventListener("click", function (ev) {
        var a = ev.target.closest && ev.target.closest('a[href^="#"]');
        if (a) { ev.preventDefault(); tell({ go: a.getAttribute("href") }); }
      });
    });
    function size() {
      var bottom = 0;
      keep.forEach(function (k) { bottom = Math.max(bottom, k.getBoundingClientRect().bottom + window.scrollY); });
      tell({ h: Math.ceil(bottom) + 2 });
    }
    size();
    if (window.ResizeObserver) new ResizeObserver(size).observe(document.body);
    setTimeout(size, 600); setTimeout(size, 2000);
  }
  if (document.readyState === "complete") only(); else addEventListener("load", only);
})();
</script>
"""


class _Mods(HTMLParser):
    """Per module (section.mod): its data-v values, the newest, and whether it holds an instrument (class inst)."""

    VOID = {"br", "img", "hr", "input", "meta", "link", "wbr", "col", "area", "source"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.mods = [], {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        sec = next((x[2] for x in reversed(self.stack) if x[0] == "section" and "mod" in x[1]), None)
        if tag == "section" and "mod" in cls and a.get("id"):
            self.mods.setdefault(a["id"], {"newest": 0, "versions": set(), "inst": False})
        if sec:
            if "ver" in cls and a.get("data-v", "").isdigit():
                self.mods[sec]["versions"].add(int(a["data-v"]))
                self.mods[sec]["newest"] = max(self.mods[sec]["newest"], int(a["data-v"]))
            if "inst" in cls:
                self.mods[sec]["inst"] = True
        if tag not in self.VOID:
            self.stack.append((tag, cls, a.get("id")))

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        while self.stack:
            if self.stack.pop()[0] == tag:
                break


def modules(html):
    """{module id: {"versions": its data-v values, "newest": the newest, "inst": whether it has an instrument}}."""
    p = _Mods()
    p.feed(html)
    p.close()
    return p.mods


def kept_page(html):
    """The page as kept: the same, with KEPT_SCRIPT before its last </body> (or at its end)."""
    at = html.lower().rfind("</body>")
    return html + KEPT_SCRIPT if at < 0 else html[:at] + KEPT_SCRIPT + html[at:]


def read_table(index):
    m = re.search(re.escape(BEGIN) + r"\s*const KEPT_DEMOS = (\{.*?\});\s*" + re.escape(END), index, re.S)
    if not m:
        return None
    try:
        t = json.loads(m.group(1))
    except json.JSONDecodeError as e:
        raise SystemExit("index.html: the KEPT_DEMOS table is not valid JSON: %s" % e)
    ok = (isinstance(t, dict) and isinstance(t.get("pages"), dict) and isinstance(t.get("demos"), dict)
          and all(isinstance(p, dict) and isinstance(p.get("date"), str) and isinstance(p.get("repo"), str) for p in t["pages"].values())
          and all(isinstance(d, dict) and all(isinstance(e, list) and len(e) == 2 and (e[0] is None or e[0] in t["pages"])
                                              and isinstance(e[1], int) for e in d.values()) for d in t["demos"].values()))
    if not ok:
        raise SystemExit('index.html: the KEPT_DEMOS table is not {"pages": {commit: {"date", "repo"}}, '
                         '"demos": {module: {version: [a commit in pages, or null, n]}}}')
    return t


def write_table(index, table):
    body = "%s const KEPT_DEMOS = %s; %s" % (BEGIN, json.dumps(table, separators=(",", ":"), sort_keys=True), END)
    new, n = re.subn(re.escape(BEGIN) + r".*?" + re.escape(END), lambda _: body, index, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("index.html has no KEPT-DEMOS table")
    return new


def git(*args, ok=False):
    """git's output, as text with its line endings kept; None on failure when ok is set."""
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True)
    if r.returncode:
        if ok:
            return None
        raise SystemExit("git %s: %s" % (" ".join(args), r.stderr.decode("utf-8", "replace").strip()))
    return r.stdout.decode("utf-8")


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


class _Outside(HTMLParser):
    """The page with every version panel (div.ver) cut out: its instruments, script and the rest."""

    def __init__(self, html):
        super().__init__(convert_charrefs=False)
        self.html, self.cuts, self.depth, self.start = html, [], 0, None
        self.lines = [0] + [m.end() for m in re.finditer("\n", html)]  # where each line starts

    def at(self):
        line, col = self.getpos()
        return self.lines[line - 1] + col

    def handle_starttag(self, tag, attrs):
        if tag != "div":
            return
        if self.depth:
            self.depth += 1
        elif "ver" in (dict(attrs).get("class") or "").split():
            self.depth, self.start = 1, self.at()

    def handle_endtag(self, tag):
        if tag == "div" and self.depth:
            self.depth -= 1
            if not self.depth:
                self.cuts.append((self.start, self.html.index(">", self.at()) + 1))

    def text(self):
        self.feed(self.html)
        self.close()
        out, last = [], 0
        for a, b in self.cuts:
            out.append(self.html[last:a])
            last = b
        return "".join(out) + self.html[last:]


def _instruments(html, name):
    """Module name's own markup outside its panels (its instruments), with whitespace folded."""
    m = re.search(r'<section id="%s"[^>]*>.*?</section>' % re.escape(name), html, re.S)
    return re.sub(r"\s+", " ", _Outside(m.group(0)).text()).strip() if m else None


def _late(full, name, mod, table):
    """Why keeping name from commit full would give an older version the wrong instruments, if it would.

    Versions with no entry get this commit's page, which is right only while the instruments are
    the ones they had. So find the last commit where the version below the newest was the newest
    and, if it has no entry, check that the module's instrument markup is the same here. (Only the
    markup: a change to the script alone is not seen.)"""
    below = [v for v in mod["versions"] if v < mod["newest"]]
    if not below or str(max(below)) in table["demos"].get(name, {}):
        return None
    prev, here = max(below), _instruments(git("show", "%s:index.html" % full), name)
    for c in git("log", "--format=%H", full, "--", "index.html").split():
        page = git("show", "%s:index.html" % c)
        m = modules(page).get(name)
        if not m or m["newest"] < prev:
            return None
        if m["newest"] == prev:
            if _instruments(page, name) == here:
                return None
            return "  %s: its instruments changed after v%d was last the newest (at %s), and v%d was never kept: keep %s" % (
                name, prev, c[:7], prev, c[:7])
    return None


def main(argv):
    args, rev, force = [], "HEAD", False
    it = iter(argv)
    for a in it:
        if a == "--at":
            rev = next(it, None) or sys.exit("--at needs a commit")
        elif a == "--force":
            force = True
        elif a.startswith("-"):
            sys.exit("unknown option %s\n\n%s" % (a, __doc__))
        else:
            args.append(a)
    if not args:
        raise SystemExit(__doc__)
    full = git("rev-parse", "--verify", rev + "^{commit}").strip()
    sha = git("rev-parse", "--short=7", full).strip()
    date = git("show", "-s", "--format=%cs", full).strip()
    html = git("show", "%s:index.html" % full)
    mods = modules(html)
    path = ROOT / "index.html"
    index = read(path)
    table = read_table(index)
    if table is None:
        raise SystemExit("index.html has no KEPT-DEMOS table (/* KEPT-DEMOS:BEGIN */ ... /* KEPT-DEMOS:END */)")
    bad = [n for n in args if n not in mods]
    if bad:
        raise SystemExit("no module %s in %s:index.html" % (", ".join(map(repr, bad)), rev))
    if not force:
        late = [x for x in (_late(full, n, mods[n], table) for n in args) if x]
        if late:
            raise SystemExit(
                "Too late to keep from %s:\n%s\n"
                "Keep the commit named instead (python3 tools/keep.py --at <commit> <module>), or, if the change was\n"
                "a fix those versions should show too, run again with --force." % (rev, "\n".join(late)))
    for name in args:
        m, demos = mods[name], table["demos"].setdefault(name, {})
        entry = [sha if m["inst"] else None, m["newest"]]
        old = demos.get(str(m["newest"]))
        if old and old != entry:
            print("warning: %s v%d was kept as %s; now %s" % (name, m["newest"], old, entry))
        demos[str(m["newest"])] = entry
        filled = [v for v in sorted(m["versions"]) if v < m["newest"] and str(v) not in demos]
        for v in filled:
            demos[str(v)] = [entry[0], v]
        older = "" if not filled else " and v%d" % filled[0] if len(filled) == 1 else " and %d older (v%d to v%d)" % (len(filled), filled[0], filled[-1])
        print("%s v%d%s -> %s" % (name, m["newest"], older, "versions/%s.html" % sha if entry[0] else "no instrument"))
    used = {e[0] for d in table["demos"].values() for e in d.values() if e[0]}
    if sha in used:
        out = ROOT / "versions" / (sha + ".html")
        out.parent.mkdir(exist_ok=True)
        if not out.exists():
            write(out, kept_page(html))
        table["pages"][sha] = {"date": date, "repo": "docs"}
    for gone in sorted(set(table["pages"]) - used):
        del table["pages"][gone]
        print("versions/%s.html is no longer used: delete it" % gone)
    write(path, write_table(index, table))


if __name__ == "__main__":
    main(sys.argv[1:])
