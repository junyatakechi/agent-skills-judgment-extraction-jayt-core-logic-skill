"""出典の書き方（references/sources.md）の計算。"""
import re

from _common import judgment_frontmatter, problem, reason_files, strip_inline, val, words


def judge(m):
    out = []
    top = val("sources", "出典を置くキー")
    src_keys = words("sources", "出典のキー")
    must = words("sources", "省かない出典のキー")
    for path, text in sorted(reason_files(m).items()):
        fm = judgment_frontmatter(text)
        if text.startswith("---\n") and fm is None:
            problem(out, path, "frontmatter が閉じていない")
        extra = [k for k in fm or {} if k != top]
        if extra:
            problem(out, path, f"frontmatter に、決まりの外のキー「{'・'.join(extra)}」がある")
        sources = (fm or {}).get(top, {})
        if fm is not None and not sources:
            problem(out, path, "frontmatter に出典が無い。出典が無ければ frontmatter を置かない")
        used = set()
        for ref in re.findall(r"（出典：([^）]*)）", strip_inline(text)):
            ref = ref.strip()
            if ref == "なし":
                continue
            ids = [x.strip() for x in ref.split(",")]
            bad = [x for x in ids if not re.fullmatch(r"S\d+", x) or x not in sources]
            if bad:
                problem(out, path, f"（出典：{ref[:40]}）が、frontmatter の {top} に定義したIDで書かれていない")
            used.update(ids)
        for sid, src in sources.items():
            for k in must:
                if not src.get(k):
                    problem(out, path, f"出典 {sid} に「{k}」が無い")
            extra = [k for k in src if k not in src_keys]
            if extra:
                problem(out, path, f"出典 {sid} に、決まりの外のキー「{'・'.join(extra)}」がある")
            if re.match(r"^v\d", src.get("version", "")):
                problem(out, path, f"出典 {sid} の version が「{src['version']}」。数字のバージョンは先頭に v を付けない")
            if sid not in used:
                problem(out, path, f"出典 {sid} が、どの理由からも指されていない")
    return {"問題": out}
