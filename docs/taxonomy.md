# 領域定義 (taxonomy)

各論文は primary domain を1つだけ持ち、配置先は `papers/<domain>/` とする。
primary domain は「論文の主貢献が、どの産業業務・現場課題を対象とするか」で決める。
何を自律実行させるか（ツール利用・マルチエージェント等）や研究手法は横断テーマとして `tags` で表す。

## primary domain の決定規則

1. 特定の業務・産業ドメインが主対象なら `02`〜`08` および `10` の該当領域を選ぶ（横断的な導入知見が主貢献の場合は除く）。
2. 複数ドメインにまたがる場合は、事例・評価・データの中心がどこにあるかで選ぶ。
3. ドメインをまたぐ総論・導入フレームワーク・成熟度・費用対効果の整理が主貢献なら `01-foundations`。
4. ドメインをまたぐ導入・運用・評価・ガバナンスの実践知見が主貢献なら `09-deployment-evaluation-governance`。
   特定ドメインの現場で検証されたものであれば、そのドメイン（`02`〜`08`、`10`）を優先し、
   導入・運用の観点は `tags` で表す。
5. 小売事業者の事業運営（商品・店舗・EC店舗運営）が主対象なら `10-retail` を選ぶ。
   小売業の論文でも顧客対応・営業支援が主対象なら `04-customer-and-commerce` とし、`industry` は `retail` とする。

| dir | 領域 | 対象とする産業課題 | 対象外の境界例 |
|---|---|---|---|
| `01-foundations` | 総論・導入フレームワーク | 産業応用のサーベイ、導入成熟度・ROIの枠組み、企業向けリファレンスアーキテクチャ、採用・定着の要因分析 | 汎用エージェントのサーベイ（産業事例の整理がないもの） |
| `02-software-and-it-operations` | ソフトウェア開発・IT運用 | 企業開発でのコーディング/テスト支援、レガシー近代化、障害対応・DevOps・IT運用の自動化 | 公開ベンチマークのみでの性能評価（現場・企業環境での検証なし） |
| `03-enterprise-knowledge-work` | 企業知識・文書・業務支援 | 社内検索・ナレッジ活用、文書処理ワークフロー、調査・企画等の知識労働、人事・調達・管理部門の業務支援 | エージェントループのない単発RAG／要約の適用 |
| `04-customer-and-commerce` | 顧客対応・営業・コマース | コンタクトセンター、顧客サポート、カスタマーサクセス、営業・マーケティング、ECの顧客対応・運営支援 | 消費者向け汎用チャットボット（業務プロセスとしての検証なし）、小売事業者の商品・店舗運営が主対象の論文（`10`） |
| `05-manufacturing-supply-chain-logistics` | 製造・サプライチェーン・物流 | 生産計画、品質検査、設備保全、現場作業支援、供給・在庫・倉庫・配送計画 | 設備や業務と結びつかないシミュレーション上のロボット制御 |
| `06-energy-infrastructure-mobility` | エネルギー・インフラ・交通 | 電力・エネルギー運用、通信ネットワーク運用、交通・モビリティ、建設、農業等の現場運用 | 個別ドメインの予測モデルで、エージェントによる業務実行を伴わないもの |
| `07-healthcare-and-life-sciences` | 医療・ライフサイエンス | 診療・病院運用の支援、医療事務、臨床ワークフロー、製薬・ライフサイエンスの研究開発プロセス | 診断精度のみのモデル評価（業務プロセスへの組み込み・専門家評価なし） |
| `08-finance-insurance-legal-public` | 金融・保険・法務・公共 | 金融・保険の業務処理と審査、法務・コンプライアンス業務、規制対応、行政・公共サービスの業務運用 | 市場予測等の単一タスク予測で、エージェント業務がないもの |
| `09-deployment-evaluation-governance` | 導入・運用・評価・ガバナンス | 本番導入経験、現場評価・モニタリング、人間監督（human-in-the-loop）の設計、安全性・セキュリティ・準拠、コストと信頼性の運用 | 特定産業利用と結びつかない汎用AgentOps（姉妹リポジトリ `../mlops-paper-investigation` の対象） |
| `10-retail` | 小売業 | 店舗運営、商品計画・マーチャンダイジング、店舗発注・棚卸・陳列、価格・販促の企画運用、EC店舗運営、店内作業支援 | 顧客対応・営業・マーケティング自体が主貢献の論文（`04` を優先）、物流・サプライチェーン全体が主貢献の論文（`05`） |

## `industry`（frontmatter）の分類

論文の主対象産業を1つ入れる。複数産業にまたがる横断研究は `cross-industry` とする。

`software-it`, `enterprise-services`, `customer-commerce`, `retail`, `manufacturing`, `supply-chain-logistics`,
`energy`, `infrastructure-telecom`, `transport-mobility`, `construction`, `agriculture`,
`healthcare`, `life-sciences`, `finance`, `insurance`, `legal`, `public-sector`, `cross-industry`

## タグ一覧（横断テーマ）

`survey`, `case-study`, `field-study`, `pilot`, `production-deployment`, `industry-collaboration`,
`multi-agent`, `tool-use`, `rag-agent`, `coding-agent`, `human-in-the-loop`,
`evaluation`, `reliability`, `security`, `privacy`, `compliance`, `cost-optimization`, `roi`,
`robotics`, `digital-twin`, `legacy-modernization`, `customer-support`, `document-workflow`

- 導入段階（`pilot`, `production-deployment` 等）は abs／本文で確認できた場合のみ付ける。
- 産業分類は `tags` ではなく `industry` フィールドで表す。

## 領域の新設・変更

- 新領域は「同種の論文が複数あり、タグでは表現できない」場合のみ本ファイルに定義して新設する。
- 一度論文を配置した領域名は変更しない（変更する場合は全ファイルの移設と frontmatter 更新を同時に行う）。
