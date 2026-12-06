"""旧形式からの移し替え（references/impl-legacy-migration.md）の計算。"""
from _common import headings, judgment_files, problem, words


def judge(m):
    out = []
    old = words("impl-legacy-migration", "旧形式の見出し")
    for path, text in sorted(judgment_files(m).items()):
        for h in headings(text, 2):
            if h in old:
                problem(out, path, f"旧形式の見出し「## {h}」がある。答え方1・2のとおりに中身を移し、章を消す")
    return {"問題": out}
