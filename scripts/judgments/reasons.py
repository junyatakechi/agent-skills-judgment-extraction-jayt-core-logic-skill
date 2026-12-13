"""理由の書き方（references/reasons.md）の計算。"""
import posixpath
import re

from _common import (first_table_header, headings, judgment_files, parts, problem, reason_files, reason_path, section,
                     table_rows, words)

ANSWERS, CONSTS = "答え方の理由", "判断定数の理由"


def _names(text, title):
    return [row[0] for row in table_rows(section(text, title))]


def _same(out, path, what, want, got):
    """2つのファイルの並びが同じかを確かめ、違えば、どちらに無いかを返す。"""
    for x in [x for x in want if x not in got]:
        problem(out, path, f"{what}「{x}」が無い")
    for x in [x for x in got if x not in want]:
        problem(out, path, f"{what}「{x}」が、判断ファイルに無い")
    if want != got and sorted(want) == sorted(got):
        problem(out, path, f"{what}の順が、判断ファイルと違う")


def _pair(out, path, judgment, text):
    """判断ファイルと理由のファイルの対応（答え方5〜7）。"""
    reason = reason_path(path)
    h2, want = headings(text, 2), words("reasons", "理由のファイルの章")
    if h2 != want:
        problem(out, reason, f"章が「{'・'.join(h2)}」。決まりは「{'・'.join(want)}」")
    link = posixpath.relpath(path, posixpath.dirname(reason))
    if f"]({link})" not in text:
        problem(out, reason, f"判断ファイルへのリンク {link} が無い")
    if posixpath.basename(reason) in judgment:
        problem(out, path, "理由のファイルを指している。指すのは、理由のファイルからの一方向にする")
    got = parts(text, ANSWERS)
    _same(out, reason, "答え方の見出し", headings(section(judgment, "答え方"), 3), headings(section(text, ANSWERS), 3))
    _same(out, reason, "判断定数", _names(judgment, "判断定数"), _names(text, CONSTS))
    for head, body in got.items():
        if not body:
            problem(out, reason, f"「{head}」に理由も「記録なし」も無い")
    consts = section(text, CONSTS)
    header, cols = first_table_header(consts), words("reasons", "判断定数の理由の表の列")
    if header is not None and header != cols:
        problem(out, reason, f"「{CONSTS}」の表の列が「{'・'.join(header)}」。決まりは「{'・'.join(cols)}」")
    if header is None and not consts.startswith("なし"):
        problem(out, reason, f"「{CONSTS}」に表も「なし」も無い")


def _unchecked(m, judgments, reasons):
    """答え方の本文が変わったのに、理由が変わっていない答え方（答え方8）。"""
    old, out = m.get("直す前のファイル") or {}, []
    for path, text in sorted(judgments.items()):
        reason = reason_path(path)
        if path not in old or reason not in old or reason not in reasons:
            continue
        was, now = parts(old[path], "答え方"), parts(text, "答え方")
        r_was, r_now = parts(old[reason], ANSWERS), parts(reasons[reason], ANSWERS)
        for head, body in now.items():
            if head in was and was[head] != body and r_was.get(head) == r_now.get(head):
                problem(out, reason, f"「{head}」は、答え方の本文が変わったのに、理由が変わっていない")
        rows = [{r[0]: r for r in table_rows(section(t, "判断定数"))} for t in (old[path], text)]
        r_rows = [{r[0]: r for r in table_rows(section(t, CONSTS))} for t in (old[reason], reasons[reason])]
        for name, row in rows[1].items():
            if name in rows[0] and rows[0][name] != row and r_rows[0].get(name) == r_rows[1].get(name):
                problem(out, reason, f"判断定数「{name}」は、値が変わったのに、理由が変わっていない")
    return out


def judge(m):
    out = []
    judgments, reasons = judgment_files(m), reason_files(m)
    for path, text in sorted(judgments.items()):
        if reason_path(path) not in reasons:
            problem(out, path, f"理由のファイル {reason_path(path)} が無い")
        else:
            _pair(out, path, text, reasons[reason_path(path)])
    for path in sorted(set(reasons) - {reason_path(p) for p in judgments}):
        problem(out, path, "対応する判断ファイルが無い")

    kinds = words("reasons", "理由の種類")
    marks = {k: words("reasons", f"{k}の印") for k in kinds}
    head = re.compile(r"^(?:\d+\.|-) （(%s)）" % "|".join(kinds))
    for path, text in sorted(reasons.items()):
        for line in section(text, ANSWERS).splitlines():
            line = line.strip()
            hit = head.match(line)
            if not hit or re.search(r"と同じ。?$", line):
                continue
            if not (line.endswith("）") and any(f"（{mk}：" in line for mk in marks[hit.group(1)])):
                problem(out, path, f"（{hit.group(1)}）の文末に「{'・'.join(marks[hit.group(1)])}」の印が無い: {line[:40]}")
    return {"問題": out, "確かめる所": _unchecked(m, judgments, reasons)}
