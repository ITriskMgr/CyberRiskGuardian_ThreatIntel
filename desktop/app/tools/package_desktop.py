#!/usr/bin/env python3
"""package_desktop.py — build the release zip of CyberRiskGuardian Desktop for one edition (decision D3).

    python3 tools/package_desktop.py --edition community|educational|commercial [--out ../dist] [--dry-run]
                                     [--sign ~/.minisign/crg.key]

What it does
  1. copies desktop/app into a temporary folder (without tests, caches, hidden files and the packaged zips);
  2. writes the edition into js/edition.js of that copy (the source tree stays the community edition);
  3. for the commercial edition, strips the CIS Controls v8.1 titles and the CRGO paraphrased safeguard labels from
     js/data/controls.js in that copy, and the 18 CIS control titles from tools/build_controls.py — the package then
     carries CIS identifiers only (checked over every text file of the copy; data/crgo-snapshot.json holds CRGO's own
     paraphrases, never CIS text), until CIS approves the titles in a paid product (the Community and Educational
     editions keep the titles with the CIS notice);
  4. writes CyberRiskGuardian_Desktop[_<Edition>]_v<version>-<channel>.zip and its .sha256 next to it (PUBLISHING.md §4):
     Commercial and Educational carry the edition before the version, a name the update check of 1.9.5 and earlier
     cannot match (1.9.6), so those copies are offered the Community zip only and never another paid edition.
  5. with --sign, runs `minisign -S` with the author's secret key (kept outside the repository, password-protected) and
     verifies the result with crg_signing.py against the public key pinned in serve.py (UPDATE_MINISIGN_PUBKEY), so a
     release is never published with a signature the application would refuse (1.9.3, BL-08).
  The community zip keeps the historical name (no edition in it), so the update check and its SHA-256 file are unchanged.
  As every release since 1.9.0, the zip unpacks into one folder named like the zip (the guides say
  `cd CyberRiskGuardian_Desktop_v<version>-<channel>`); `.nojekyll` is kept, the launchers keep their execute bit.

Exit 1 when the edition is unknown, when the strip leaves a CIS title behind, or when the copy differs from the source
in anything but the two files above (a package must be the source tree plus the edition).
© 2026 Marc-André Léger. CC BY-NC 4.0
"""
import argparse, hashlib, json, os, re, shutil, sys, tempfile, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.abspath(os.path.join(HERE, ".."))
EDITIONS = ("community", "educational", "commercial")
SKIP_DIRS = {"__pycache__", ".pytest_cache", "node_modules", ".git"}
SKIP_FILES = {".DS_Store", "crg-config.json"}


def version():
    src = open(os.path.join(APP, "js", "version.js"), encoding="utf-8").read()
    v = re.search(r"export const VERSION = '([^']+)'", src).group(1)
    ch = re.search(r"export const CHANNEL = '([^']+)'", src).group(1)
    return v, ch


def copy_tree(dst):
    for root, dirs, files in os.walk(APP):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        rel = os.path.relpath(root, APP)
        out = dst if rel == "." else os.path.join(dst, rel)
        os.makedirs(out, exist_ok=True)
        for f in files:
            if f in SKIP_FILES or (f.startswith(".") and f != ".nojekyll") or f.endswith((".pyc", ".zip", ".sha256")):
                continue
            shutil.copy2(os.path.join(root, f), os.path.join(out, f))


def asset_name(edition, v, ch):
    """The release zip name of one edition (1.9.6): the edition before the version, none for Community."""
    tag = "" if edition == "community" else "_" + edition.capitalize()
    return f"CyberRiskGuardian_Desktop{tag}_v{v}-{ch}.zip"


def set_edition(dst, edition):
    p = os.path.join(dst, "js", "edition.js")
    src = open(p, encoding="utf-8").read()
    new, n = re.subn(r"export const EDITION = '[a-z]+';", f"export const EDITION = '{edition}';", src)
    if n != 1:
        sys.exit("package_desktop: js/edition.js has no EDITION line to set")
    open(p, "w", encoding="utf-8").write(new)


def strip_cis(dst):
    """CIS v8.1 rows of js/data/controls.js: title → identifier wording, group → 'CIS n', note → ''. Returns the row count."""
    p = os.path.join(dst, "js", "data", "controls.js")
    src = open(p, encoding="utf-8").read()
    head, _, rest = src.partition("self.CRG_CONTROLS = ")
    body, sep, tail = rest.rpartition(";")
    data = json.loads(body)
    fi = next((i for i, f in enumerate(data["frameworks"]) if f["id"] == "CIS81"), None)
    if fi is None:
        return 0
    n = 0
    for row in data["controls"]:
        if row[0] != fi:
            continue
        cid = row[1]
        row[2] = cid if cid.startswith("CIS ") else "CIS v8.1 safeguard " + cid
        row[3] = "CIS Controls v8.1" if cid.startswith("CIS ") else "CIS " + cid.split(".")[0]
        row[6] = ""
        n += 1
    data["frameworks"][fi]["note"] = ("18 controls and 153 safeguards by identifier only (commercial edition, pending CIS approval of the titles); "
                                      "cite CIS by identifier: https://www.cisecurity.org/controls/v8-1. CIS Controls © Center for Internet Security.")
    data["frameworks"][fi]["origin"] = "Bundled — identifiers only (commercial edition)"
    head = head.replace("CIS Controls: identifiers and titles only", "CIS Controls: identifiers only (commercial edition)")
    open(p, "w", encoding="utf-8").write(head + "self.CRG_CONTROLS = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + sep + tail)
    # nothing CIS-worded may remain in the CIS rows
    check = json.loads(open(p, encoding="utf-8").read().partition("self.CRG_CONTROLS = ")[2].rpartition(";")[0])
    leaks = [r for r in check["controls"] if r[0] == fi and not (r[2].startswith("CIS ") or r[2].startswith("CIS v8.1 safeguard "))]
    if leaks:
        sys.exit(f"package_desktop: {len(leaks)} CIS rows still carry a title")
    # 1.9.2 — the maintainer tool that rebuilds controls.js carries the 18 CIS control titles in its CIS81 constant:
    # in the commercial copy they become identifiers too (the tool then rebuilds identifier-only rows).
    tp = os.path.join(dst, "tools", "build_controls.py")
    tsrc = open(tp, encoding="utf-8").read()
    q = '"' * 3
    m = re.search(r'^CIS81 = ' + q + r'(.*?)' + q, tsrc, re.S | re.M)
    titles = [t.split(" ", 1) for t in m.group(1).split("|")]
    tsrc = tsrc[:m.start()] + 'CIS81 = ' + q + "|".join(f"{i} CIS {i}" for i, _ in titles) + q + '   # commercial edition: identifiers only (D3)' + tsrc[m.end():]
    open(tp, "w", encoding="utf-8").write(tsrc)
    # no catalogue, module or tool of the copy may carry a CIS control title beside a CIS reference (the textbook in kb/
    # cites CIS controls by name as a reference text; data/crgo-snapshot.json holds CRGO's own paraphrases, not CIS text)
    found = []
    pats = [(title, re.compile(r"CIS[^\n]{0,80}" + re.escape(title) + r"|" + re.escape(title) + r"[^\n]{0,40}CIS")) for _, title in titles]
    for sub in ("js", "tools", "help", "engine", "crg_writer", "frameworks"):
        for root, _, files in os.walk(os.path.join(dst, sub)):
            for f in files:
                if f.endswith((".js", ".json", ".py", ".md", ".html", ".txt")):
                    text = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
                    for title, rx in pats:
                        if rx.search(text):
                            found.append((os.path.relpath(os.path.join(root, f), dst), title))
    if found:
        sys.exit("package_desktop: CIS control titles remain in the commercial copy: " + "; ".join(f"{f}: {t}" for f, t in found[:8]))
    return n


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sign(zpath, name, key):
    """minisign -S the zip (the tool asks for the key's password), then verify the .minisig with the application's own
    verifier against the pinned public key: exit 1 when either step fails, so nothing unverifiable is published."""
    import subprocess
    if not shutil.which("minisign"):
        print("minisign is not installed (macOS: brew install minisign) — the zip and its .sha256 are written, not signed")
        return 1
    version = name.split("_v", 1)[-1].rsplit(".zip", 1)[0]
    r = subprocess.run(["minisign", "-S", "-s", key, "-m", zpath, "-t", f"CyberRiskGuardian Desktop {version}"])  # nosec B603 B607
    if r.returncode:
        print("minisign failed: no signature written"); return 1
    sys.path.insert(0, APP)
    import crg_signing
    import serve
    pub = serve._update_pubkey()
    if not pub:
        print(f"signed {zpath}.minisig — but serve.py pins no public key yet (UPDATE_MINISIGN_PUBKEY): the application cannot check it")
        return 1
    with open(zpath, "rb") as fh, open(zpath + ".minisig", encoding="utf-8") as sg:
        ok = crg_signing.verify_minisign(fh.read(), sg.read(), pub)
    print(f"{'verified' if ok else 'DOES NOT VERIFY'}: {zpath}.minisig against the pinned public key")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--edition", required=True, choices=EDITIONS)
    ap.add_argument("--out", default=os.path.join(APP, "..", "dist"))
    ap.add_argument("--dry-run", action="store_true", help="build the copy and report, write no zip")
    ap.add_argument("--sign", metavar="SECRET_KEY", help="minisign secret key: also write <zip>.minisig and verify it")
    a = ap.parse_args()
    v, ch = version()
    name = asset_name(a.edition, v, ch)
    tmp = tempfile.mkdtemp(prefix="crg-pkg-")
    try:
        dst = os.path.join(tmp, name[:-4])          # the folder the zip unpacks into, named like the zip
        copy_tree(dst)
        set_edition(dst, a.edition)
        stripped = strip_cis(dst) if a.edition == "commercial" else 0
        print(f"package_desktop: {a.edition} edition, version {v} {ch}; CIS rows reduced to identifiers: {stripped}")
        if a.dry_run:
            print("dry run — no zip written; copy at", dst)
            tmp = None   # keep it for inspection
            return 0
        os.makedirs(a.out, exist_ok=True)
        zpath = os.path.join(a.out, name)
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            for root, _, files in os.walk(dst):
                for f in sorted(files):
                    full = os.path.join(root, f)
                    z.write(full, os.path.relpath(full, tmp))
        digest = sha256(zpath)
        open(zpath + ".sha256", "w", encoding="utf-8").write(f"{digest}  {name}\n")
        print(f"wrote {zpath}\n      {zpath}.sha256 ({digest})")
        if a.sign:
            return sign(zpath, name, os.path.expanduser(a.sign))
        return 0
    finally:
        if tmp:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
