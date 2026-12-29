"""Collects each app's site/ folder into one public site. Usage: python3 sync.py daystood slowlens ...
Then commit and push: GitHub Pages serves this at https://neilpasricha.github.io/apps/"""
import html, pathlib, re, shutil, sys
here = pathlib.Path(__file__).parent.resolve()
for slug in sys.argv[1:]:
    source = here.parent / slug / "site"
    text = "".join(p.read_text() for p in source.rglob("*.html"))
    if "SUPPORT_EMAIL" in text or not (source / "index.html").exists():
        sys.exit(f"{slug}: not ready, the site is missing or still has the placeholder address")
    shutil.copytree(source, here / slug, dirs_exist_ok=True)
rows = []
for page in sorted(here.glob("*/index.html")):
    text = page.read_text()
    name = re.search(r"<title>(.*?)</title>", text, re.S)[1].partition(":")[0].strip()
    about = re.search(r'name="description"\s+content="(.*?)"', text, re.S)
    rows.append(f'<li><a href="{page.parent.name}/index.html"><strong>{name}</strong></a><br>{about[1] if about else ""}</li>')
(here / "index.html").write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Small, private iPhone apps</title><style>body{font:18px/1.5 -apple-system,system-ui,sans-serif;max-width:620px;margin:0 auto;padding:56px 24px;color:#17211b;background:#fafbf9}h1{font-size:34px;line-height:1.15;margin:0 0 8px}ul{list-style:none;padding:0}li{padding:18px 0;border-top:1px solid #d5dcd6}a{color:inherit}@media(prefers-color-scheme:dark){body{color:#e8eee9;background:#101512}li{border-color:#2a332d}}</style><h1>Small, private iPhone apps</h1><p>No accounts. No tracking. Your data stays on your device.</p><ul>' + "".join(rows) + "</ul></html>\n")
print(len(rows), "apps on the site")
