# AGENTS.md — 本リポジトリで作業する LLM への指示

本ファイルが本リポジトリにおける指示の正である（`CLAUDE.md` はこれを参照するだけ）。
作業前に必ず `docs/taxonomy.md` と `docs/inclusion-criteria.md`、`templates/paper.md` を読むこと。

## 1. 対象条件（必須）

- 対象は **arXiv 論文のみ**。arXiv 以外の論文・記事は登録しない。
- **Agentic AI の産業利用が主テーマ**の論文のみ。定義と判断基準は `docs/inclusion-criteria.md` に従う。
  汎用エージェントの能力・ベンチマーク論文は、産業文脈が確認できない限り登録しない。
- PDF 本体は保存しない。`https://arxiv.org/abs/<arxiv_id>` へのリンクのみを記録する。

## 2. 真実性（必須・捏造禁止）

- `arxiv_id` / タイトル / 著者 / 年は、arXiv の abs ページを実際に取得して確認してから書く。確認できない値は書かない。
- 論文の主張・評価結果・数値・導入状況（PoC / 実験運用 / 本番運用等）は、abs ページ（必要なら本文）で
  確認できた範囲のみ記述する。未確認事項は「未確認」と明記し、推測で埋めない。
  特に「産業界で導入されている」と要約にない限り断定しない。
- 同じ `arxiv_id` の論文を二重に登録しない。追加前に `papers/index.yaml` と `papers/` 配下を検索して重複を確認する。

## 3. ファイル規約

- 配置先：`papers/<domain>/<arxiv-id-without-version>-<english-slug>.md`
  - 例：`papers/05-manufacturing-supply-chain-logistics/2401.01234-plant-inspection-agent.md`
- frontmatter（YAML）に必須項目：`arxiv_id`, `arxiv_version`, `title`, `authors`, `year`,
  `domain`, `industry`, `tags`, `status`, `url`
  - `industry` は `docs/taxonomy.md` の産業分類から1つ（横断研究は `cross-industry`）。
- 本文は `templates/paper.md` の固定見出しをそのまま使う（見出し名を変更しない）。
- `domain` は `docs/taxonomy.md` に定義された10領域のいずれか1つ。
  業務ドメイン（`02`〜`08`、`10`）と横断テーマ（`01`, `09`）の判断は taxonomy の決定規則に従う。

## 4. Subagent を使った並列調査

- 調査は `docs/execution.md` の Wave 構成に従う：Scout（候補探索）→ Researcher（執筆）→ Verifier（検証）→ Integrator（集約）。
- **README.md の論文リストと `papers/index.yaml` を編集できるのは統合担当（メインセッション）のみ。**
  Subagent は割り当てられた論文ファイルのみを書く（権限マトリクスは `docs/execution.md`）。
- 集約は手編集せず `scripts/build_index.py` で生成し、`scripts/validate.py` で検証する。

## 5. 実行コマンド（OpenCode）

- `/agentic-investigate <1領域あたり目標件数>` — 並列調査全体の起動（`.opencode/commands/agentic-investigate.md`）
- `/agentic-aggregate` — index.yaml / README 論文リストの再生成と検証（`.opencode/commands/agentic-aggregate.md`）

## 6. 姉妹リポジトリとの境界

- 汎用の運用・ライフサイクル管理（AgentOps / LLMOps / MLOps）が主テーマで、
  特定の産業利用と結びついていない論文は、姉妹リポジトリ `../mlops-paper-investigation` 側で扱う。
- 本リポジトリに登録するのは、エージェントが実際の産業業務・現場・組織プロセスに組み込まれる／
  組み込むための研究（事例・実証・導入知見・現場評価を含む）に限る。
