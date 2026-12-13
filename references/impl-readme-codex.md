# README に書く Codex での使い方

## 扱うこと

README を書くとき、Claude Code のほかに Codex での使い方を書くか、書くならどの章にどう書くか

## 答え方

### 0. 判断全体

実装の判断。README の章と書かないものは、この判断では答えない（→ [README](readme-contents.md)）。

### 1. Claude Code でしか使えない道具に頼るスキルを除き、Codex での使い方も書く

README には、Claude Code での使い方だけを書かない。Codex での使い方も書く。ただし、Claude Code でしか使えない道具（Claude in Chrome など）に頼るスキルの README には、Codex での使い方を書かない。

### 2. 名前は「Codex」と書く

名前は「Codex」と書く。「Codex アプリ」と書かない。

### 3. 章ごとに、次の形で書く

| 章 | 書くこと |
|---|---|
| `## 必要なもの` | 1行に「Claude Code か Codex」と書き、それぞれの公式の文書へのリンクを付ける |
| `## インストール` | 「プロジェクトのフォルダで、Claude Code では `.claude/skills/` に、Codex では `.agents/skills/` にクローンする。」と書き、`.claude/skills/<スキル名>` にクローンするコマンドを1つ書く。Codex では `.agents/skills/` に替えることを、別の文で重ねて書かない。`~/.claude/skills/`・`~/.agents/skills/` にクローンする手順を書かない |
| `## セットアップ` | コマンドにスキルの置き場があれば、`.claude/skills/` で書き、Codex では `.agents/skills/` に替えると書く |
| `## 使い方` | Codex では、例の `/` を `$` に替えて指名すると書く |

コマンドと頼み方の例は、Claude Code の形で1つだけ書く。Codex の分を別に並べない。

### 4. どちらのAIエージェントにも当てはまる文では、「Claude」と書かず「AIエージェント」と書く

「Claude に接続した」「Claude に渡さない」「Claude Code を起動するフォルダ」のように、どちらのAIエージェントにも当てはまる文では、「Claude」「Claude Code」と書かない。「AIエージェント」と書く。

## 判断定数

なし

## 未決

なし

## 求める材料

| 材料 | 種類 | 必須 | 形 | 無いとき |
|---|---|---|---|---|
| README の本文 | 対象の値 | ○ | 文章 | 判断できない |
| スキルが頼る道具 | 対象の値 | — | 道具の名前。例：`["Claude in Chrome"]` | Claude Code でしか使えない道具に頼るかが分からないと添える |

## 計算

なし

## 道具

なし
