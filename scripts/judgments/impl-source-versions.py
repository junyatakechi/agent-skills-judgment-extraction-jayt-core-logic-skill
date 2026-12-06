"""出典のバージョン違い（references/impl-source-versions.md）の計算。"""
from _common import judgment_files, judgment_frontmatter, problem, val


def judge(m):
    out = []
    top = val("sources", "出典を置くキー")
    for path, text in sorted(judgment_files(m).items()):
        seen = {}
        for sid, src in ((judgment_frontmatter(text) or {}).get(top, {}) or {}).items():
            key = (src.get("name"), src.get("url"), src.get("version"))
            if key in seen:
                problem(out, path, f"出典 {sid} が、{seen[key]} と同じ資料の同じバージョン（{src.get('name')} {src.get('version')}）。1つのIDにまとめる")
            else:
                seen[key] = sid
    return {"問題": out}
