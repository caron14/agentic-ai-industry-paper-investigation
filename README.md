# Agentic AI for Industry Paper Investigation

**Agentic AI の産業利用に絞った** arXiv 論文のみ（オープンアクセス）を調査し、要約を整理・蓄積するリポジトリ。
本リポジトリは LLM（Claude Code / OpenCode 等）が参照・編集することを前提として設計されている。指示の正は `AGENTS.md`。

## 対象範囲

- Agentic AI（複数ステップの計画・ツール利用・環境/システム操作・検証を行う LLM エージェント）の
  **産業利用が主テーマ**の論文のみ。汎用エージェントの能力・ベンチマーク論文は、
  産業現場・業務文脈での検証や事例が確認できない限り対象外（詳細は `docs/inclusion-criteria.md`）。
- 発行元は **arXiv のみ**。arXiv 以外（会議・ジャーナル・ブログ等）は対象外。
- PDF 本体は同梱せず、arXiv ページへのリンクと要約のみを記録する。
- 汎用の運用・ライフサイクル管理（AgentOps / LLMOps / MLOps）が主テーマの論文は、
  姉妹リポジトリ `../mlops-paper-investigation` で扱う。

## 領域（primary domain）

論文は対象とする産業業務・現場課題ごとに9領域に分類する。定義・境界例・決定規則は `docs/taxonomy.md`。

| dir | 領域 |
|---|---|
| `01-foundations` | 総論・導入フレームワーク |
| `02-software-and-it-operations` | ソフトウェア開発・IT運用 |
| `03-enterprise-knowledge-work` | 企業知識・文書・業務支援 |
| `04-customer-and-commerce` | 顧客対応・営業・コマース |
| `05-manufacturing-supply-chain-logistics` | 製造・サプライチェーン・物流 |
| `06-energy-infrastructure-mobility` | エネルギー・インフラ・交通 |
| `07-healthcare-and-life-sciences` | 医療・ライフサイエンス |
| `08-finance-insurance-legal-public` | 金融・保険・法務・公共 |
| `09-deployment-evaluation-governance` | 導入・運用・評価・ガバナンス |

各論文は frontmatter の `industry` フィールドにも対象産業を1つ記録する（横断研究は `cross-industry`）。

## 調査の実行方法

OpenCode では `/agentic-investigate <1領域あたりの目標件数>`（例：`/agentic-investigate 5`）で、
Subagent を最大限並列化した調査を実行する。
役割分担・Wave 構成・書き込み権限は `docs/execution.md`、
検証と一覧更新は `/agentic-aggregate` コマンドを参照。

## 論文リスト

<!-- PAPER-LIST:START -->
（論文はまだ登録されていません。`/agentic-investigate` で調査を開始してください。）
<!-- PAPER-LIST:END -->
