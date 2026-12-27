"""Draws stats.svg: contributions, projects and languages of my public code.

Usage: python3 stats.py OUTPUT [LOCAL_FOLDER]
Without LOCAL_FOLDER it asks GitHub (needs GITHUB_TOKEN). Standard library only.
Each file is counted once, so a libft copied into five projects weighs as one,
and the MiniLibX folders are skipped because I did not write them.
"""
import hashlib, json, os, pathlib, subprocess, sys, tempfile, urllib.request

USER, ORG = "diegomontanari", "diegomontanari-42"
LANGS = {".c": "C", ".h": "C", ".cpp": "C++", ".hpp": "C++", ".py": "Python", ".sh": "Shell"}
COLORS = {"C": "#f9f9f9", "C++": "#35C4B4", "Python": "#E8CDB0", "Shell": "#6B5BE8"}
SKIP = ("mlx", "minilibx")
GLYPHS = json.load(open(pathlib.Path(__file__).with_name("glyphs.json"), encoding="utf-8"))


def api(path, body=None):
    req = urllib.request.Request("https://api.github.com/" + path, body and json.dumps(body).encode(),
                                 {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"]})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def count(folders):
    seen, size = set(), {}
    for folder in folders:
        for f in sorted(pathlib.Path(folder).rglob("*")):
            lang = LANGS.get(f.suffix.lower())
            parts = [p.lower() for p in f.relative_to(folder).parts]
            if not lang or ".git" in parts or any(p.startswith(SKIP) for p in parts) or not f.is_file():
                continue
            data = f.read_bytes()
            key = hashlib.sha1(data).digest()
            if key not in seen:
                seen.add(key)
                size[lang] = size.get(lang, 0) + len(data)
    return size


def collect():
    repos = api(f"orgs/{ORG}/repos?per_page=100&type=public") + api(f"users/{USER}/repos?per_page=100")
    repos = [r for r in repos if not r["fork"] and not r["private"] and r["name"] not in (USER, "42-Common-Core")]
    query = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions}}}}"
    answer = api("graphql", {"query": query, "variables": {"u": USER}})
    total = answer["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    with tempfile.TemporaryDirectory() as tmp:
        for r in repos:
            subprocess.run(["git", "clone", "-q", "--depth", "1", r["clone_url"], f"{tmp}/{r['name']}"], check=True)
        return total, len(repos), count([f"{tmp}/{r['name']}" for r in repos])


def text(s, x, y, size, font="body", fill="#f9f9f9", spacing=0):
    f = GLYPHS[font]
    k, out = size / f["em"], []
    for ch in s:
        width, path = f["glyphs"][ch]
        if path:
            out.append(f'<path transform="translate({x:.1f} {y}) scale({k:.4f} {-k:.4f})" d="{path}"/>')
        x += width * k + spacing
    return f'<g fill="{fill}">{"".join(out)}</g>', x


def draw(contributions, projects, size):
    w, h, m = 830, 250, 40
    total = sum(size.values())
    langs = sorted(((v / total, n) for n, v in size.items() if v / total >= .005), reverse=True)
    label = f"{contributions} contributions in the last year, {projects} public projects. " + \
            ", ".join(f"{n} {s:.0%}" for s, n in langs)
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><title>{label}</title>'
         f'<rect width="{w}" height="{h}" rx="10" fill="#0a0a0a"/>']
    for x, n, what in ((m, contributions, "contributions in the last year"), (w / 2 + 10, projects, "public projects")):
        p += [text(f"{n:,}", x, 92, 68, "title")[0], text(what, x, 120, 17, fill="#a8a8a8")[0]]
    p.append(f'<clipPath id="b"><rect x="{m}" y="156" width="{w - 2 * m}" height="12" rx="6"/></clipPath><g clip-path="url(#b)">')
    x, scale = m, (w - 2 * m) / sum(s for s, _ in langs)
    for s, n in langs:
        p.append(f'<rect x="{x:.1f}" y="156" width="{s * scale - 2:.1f}" height="12" fill="{COLORS[n]}"/>')
        x += s * scale
    p.append("</g>")
    x = m
    for s, n in langs:
        p.append(f'<circle cx="{x + 5:.1f}" cy="203" r="5" fill="{COLORS[n]}"/>')
        g, x = text(n, x + 18, 209, 18)
        p.append(g)
        g, x = text(f"{s:.0%}" if s >= .01 else "<1%", x + 7, 209, 18, fill="#a8a8a8")
        p.append(g)
        x += 30
    return "".join(p) + "</svg>"


if __name__ == "__main__":
    if len(sys.argv) > 2:
        folders = [d for d in pathlib.Path(sys.argv[2]).iterdir() if d.is_dir()]
        data = int(os.environ.get("CONTRIBUTIONS", 0)), len(folders), count(folders)
    else:
        data = collect()
    print(data)
    pathlib.Path(sys.argv[1]).write_text(draw(*data), encoding="utf-8")
