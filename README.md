# Agentic AI for Industry Paper Investigation

Agentic AI の**産業利用**に絞って arXiv の論文を調査し、要約・導入状況・運用上の知見を領域別に整理しているリポジトリです。

## 収録方針

- **対象テーマ**: 複数ステップの計画・ツール利用・外部システム操作・検証などを行う LLM ベースのエージェント（Agentic AI）を、実際の企業業務や産業現場へ適用・導入・評価した研究を対象としています。
- **対象外**: 汎用エージェントの能力比較やベンチマーク提案のみで産業文脈の確認できない論文、および特定産業と結びつかない一般的な MLOps / AgentOps 寄りの論文は対象外としています。
- **出典とライセンス配慮**: 誰でも参照できる **arXiv 論文のみ**を対象とし、PDF 本体は格納せず arXiv ページへのリンクと調査メモのみをまとめています。

## 分類（10領域）

論文は主に対象とする産業業務・現場課題に応じて、以下の10領域に分類しています。各論文ファイルのフロントマターには、対象産業（`industry`、横断研究は `cross-industry`）もあわせて記録しています。

| ディレクトリ | 領域 |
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
| `10-retail` | 小売業 |

## Best Paper 30（注目論文30選）

収録した77件の中から、産業現場での実証の強さを軸に選んだ30件です。

### 選定基準

1. **現場証跡の強さ**: 本番運用（`production-deployment`）／現場調査（`field-study`）／パイロット／実企業データ・専門家評価の有無
2. **定量的な業務指標**: オンラインA/Bテスト、本番テレメトリ、処理時間・コスト・正確性のベースライン比較、利用規模（件数・ユーザー数）
3. **運用知見の具体性**: 連携システム、人間監督（HITL）の設計、失敗モードや否定的結果まで報告されているか
4. **領域カバレッジ**: 全10領域から選出（1領域上限5件を目安。`10-retail` は登録1件のみのため1件）

順位は「証跡の強さ」の目安であり、被引用数や外部評価に基づくものではありません。全論文は arXiv プレプリント（査読前であり得る）であり、数値や導入状況は論文中で確認できた範囲に基づいています（試算・推定値と実測は区別して記しています）。

### 一覧（証跡の強い順）

| 順位 | 論文 | arXiv | 領域 | 選定理由 |
|---:|---|---|---|---|
| 1 | [Building Customer Support AI Agents at 100M-User Scale: An Evaluation-Driven Framework](papers/04-customer-and-commerce/2606.08867-building-customer-support-ai-agents-at-100m-user-scale-an.md) | [2606.08867](https://arxiv.org/abs/2606.08867) | 04 顧客・コマース | 5つの本番展開＋大規模A/Bテスト。AI取引NPS +37ポイント、セルフサービス率 +29ポイント（従来エージェント版比）で、オフライン評価とオンライン成果の相関まで検証 |
| 2 | [Learning from Unreliable Operator References: Claim-Level Rewards for Customer Support Agents](papers/04-customer-and-commerce/2611.34341-learning-from-unreliable-operator-references-claim-level.md) | [2611.34341](https://arxiv.org/abs/2611.34341) | 04 顧客・コマース | 本番ランダム化A/Bテスト（8日間、各群約17.5K会話）。自動化率 63.3→80.8%、顧客あたりオペレータ時間 −30.4%、相談エラー 25.9→9.3%（専門家レビュー） |
| 3 | [Catching Developers in the Flow: Low-Latency Agentic Program Repair at Google Scale](papers/02-software-and-it-operations/2610.07289-catching-developers-in-the-flow-low-latency-agentic-program.md) | [2610.07289](https://arxiv.org/abs/2610.07289) | 02 ソフトウェア・IT運用 | Google全体展開。295,508件の変更へ修正提案し28,554件が適用、手動評価195件で精度67.18%。テレメトリ＋開発者インタビューで「提案が遅れると自力修正が始まる」という運用知見まで取得 |
| 4 | [Self-evolving Agentic Customer Support System at LinkedIn](papers/04-customer-and-commerce/2608.10224-self-evolving-agentic-customer-support-system-at-linkedin.md) | [2608.10224](https://arxiv.org/abs/2608.10224) | 04 顧客・コマース | 本番トラフィックでの2週間ランダム化A/Bテスト。ルーティング精度 38.2→68.8%、QAセルフサーブ +9.0ポイント、キャンセル +4.8ポイント。段階的ロールアウト／ロールバック前提の自己進化設計 |
| 5 | [Screen Before You Serve: Simulation for Production Customer Experience AI Agents at 140M Scale](papers/04-customer-and-commerce/2609.30137-screen-before-you-serve-simulation-for-production-customer.md) | [2609.30137](https://arxiv.org/abs/2609.30137) | 04 顧客・コマース | Nubank本番（展開済み4版）で、シミュレータ順位と本番順位の相関（Pearson r=0.74）を確認した上でライブA/Bを実施（SSR +4.90ポイント、tNPS +36.69ポイント）。「本番に出す前にスクリーニングで測る」方法そのものが貢献 |
| 6 | [Learning Selective LLM Autonomy from Copilot Feedback in Enterprise Customer Support Workflows](papers/04-customer-and-commerce/2604.23855-learning-selective-llm-autonomy-from-copilot-feedback-in.md) | [2604.23855](https://arxiv.org/abs/2604.23855) | 04 顧客・コマース | 本番オンラインA/Bテストで平均オペレータ対応時間 227→139秒（−39%）・品質低下なし・45%完全自動化。オフライン tool accuracy 79.15%（最強ゼロショット比較47.78%） |
| 7 | [Traffic-R1: Reinforced LLMs Bring Human-Like Reasoning to Traffic Signal Control Systems](papers/06-energy-infrastructure-mobility/2508.02344-traffic-r1-reinforced-llms-bring-human-like-reasoning-to.md) | [2508.02344](https://arxiv.org/abs/2508.02344) | 06 エネルギー・インフラ・交通 | 中国の都市10交差点に実配備（毎日55,000人超に影響）、6週間のA/Bテストで平均キュー 34.5→31.3（−9.3%）、現場作業時間 約75%削減。シミュレーション／分布外インシデント評価も併記 |
| 8 | [Progressive Crystallization: Turning Agent Exploration into Deterministic, Lower-Cost Workflows in Production](papers/02-software-and-it-operations/2607.07052-progressive-crystallization-turning-agent-exploration-into.md) | [2607.07052](https://arxiv.org/abs/2607.07052) | 02 ソフトウェア・IT運用 | Microsoft Azure Networking の本番プラットフォーム8か月運用。インシデント量が約倍増する中でコスト/件 −70%超、一般カテゴリ90%超を自律解決、平均解決時間 数時間→数分、誤検知修復率5%未満。「探索した手順を決定論化する」運用パターンが明快 |
| 9 | [Banking Done Right: Redefining Retail Banking with Language-Centric AI](papers/08-finance-insurance-legal-public/2510.07645-banking-done-right-redefining-retail-banking-with-language.md) | [2510.07645](https://arxiv.org/abs/2510.07645) | 08 金融・保険・法務・公共 | マレーシアの規制認可AIネイティブ銀行（Ryt Bank）の本番導入。50,000人超のユーザー・月約80,000件の取引、本番ログでハルシネーション1.5%未満、資金移動への2要素認証・人間確認を規制要件として組み込み |
| 10 | [Autonomous Incident Resolution at Hyperscale: An Agentic AI Architecture for Network Operations](papers/06-energy-infrastructure-mobility/2606.09122-autonomous-incident-resolution-at-hyperscale-an-agentic-ai.md) | [2606.09122](https://arxiv.org/abs/2606.09122) | 06 エネルギー・インフラ・交通 | 大手クラウド事業者の本番ネットワーク運用に導入済み。理解済み障害モードで自律解決率90%超、解決時間 数時間→数分（2桁改善）、誤修復5%未満、顧客可視影響ゼロと報告。※標本規模・観測期間の詳細は未確認のため順位を留保 |
| 11 | [LogSage: An LLM-Based Framework for CI/CD Failure Detection and Remediation with Industrial Validation](papers/02-software-and-it-operations/2506.03691-logsage-an-llm-based-framework-for-ci-cd-failure-detection.md) | [2506.03691](https://arxiv.org/abs/2506.03691) | 02 ソフトウェア・IT運用 | ByteDanceで1年間の産業導入、107万回超の実行を処理しエンドツーエンド精度80%超。367件ベンチマークで精度98%超・F1 +38ポイント |
| 12 | [Hybrid LLM-Deterministic Pipelines for Enterprise-Scale Code Migration at Bloomberg](papers/02-software-and-it-operations/2611.05457-hybrid-llm-deterministic-pipelines-for-enterprise-scale-code.md) | [2611.05457](https://arxiv.org/abs/2611.05457) | 02 ソフトウェア・IT運用 | Bloombergの実キャンペーン2,333件のPRから729件の移行が完了。律速は生成ではなく所有チームのレビュー・テスト・デプロイコストだった、と帰結データから正直に分析（1,000人日超は推定と明記） |
| 13 | [IDP AutoOpt: Agent-Driven Optimization of Document Processing Pipeline Configurations](papers/03-enterprise-knowledge-work/2607.26075-idp-autoopt-agent-driven-optimization-of-document-processing.md) | [2607.26075](https://arxiv.org/abs/2607.26075) | 03 企業知識・業務支援 | 複数顧客案件への本番展開（月数千万ページ規模の事例含む）。held-outテストで精度88.0%・$0.022/page、人間専門家81.6%・$0.102/pageと上回り4.6倍低コスト。テストに構造的にアクセスさせない評価設計 |
| 14 | [IDP Accelerator: Agentic Document Intelligence from Extraction to Compliance Validation](papers/03-enterprise-knowledge-work/2602.23481-idp-accelerator-agentic-document-intelligence-from.md) | [2602.23481](https://arxiv.org/abs/2602.23481) | 03 企業知識・業務支援 | 医療・金融・法務等への展開を報告し、医療プロバイダ本番では精度94→98%、運用コスト−77%、レイテンシ−80%（月300時間削減）。※一部数値は外部事例報告の引用由来という留保あり |
| 15 | [Lines and Ladders: A Context-Aware Multi-Agent Framework for Large-Scale Retail Price Taxonomy](papers/10-retail/2608.12674-lines-and-ladders-a-context-aware-multi-agent-framework-for.md) | [2608.12674](https://arxiv.org/abs/2608.12674) | 10 小売業 | Walmartの本番価格ガバナンス（実カタログ約100万アイテム規模）。単一エージェント Lines F1 0.64→3エージェント版0.83、専門家監査1,000件で精度>90%。`10-retail` 唯一の登録論文であり証跡も強い |
| 16 | [Agent Security Meets Regulatory Reality -- A Practitioner Systematization of Autonomous-Agent Threats and Controls in Regulated Financial Systems](papers/08-finance-insurance-legal-public/2606.29142-agent-security-meets-regulatory-reality-a-practitioner.md) | [2606.29142](https://arxiv.org/abs/2606.29142) | 08 金融・保険・法務・公共 | 消費者信用KYCの本番導入が中心証拠。自動経路で約5件中4件が当日解決（導入前は全件2〜3日）。旧ポリシーRAGによる過剰検証や正当な申込者の約9人に1人が2FA前提で自動経路を利用できない、等の否定的結果まで報告 |
| 17 | [MADP: A Multi-Agent Pipeline for Sustainable Document Processing with Human-in-the-Loop](papers/03-enterprise-knowledge-work/2605.17159-madp-a-multi-agent-pipeline-for-sustainable-document.md) | [2605.17159](https://arxiv.org/abs/2605.17159) | 03 企業知識・業務支援 | 本番展開955件の実文書で97.0%が自動完結。層化100件のアブレーションで直接LLM 60.0%→完全構成98.5%と寄与を切り分け。FTE・CO₂削減率（約70%等）はシナリオ試算であり実測でないと明記 |
| 18 | [UniDataAgent: An Ontology-Grounded Agent for Enterprise Question-to-Report Automation](papers/03-enterprise-knowledge-work/2609.27257-unidataagent-an-ontology-grounded-agent-for-enterprise.md) | [2609.27257](https://arxiv.org/abs/2609.27257) | 03 企業知識・業務支援 | 中国聯通に導入済み。実際の企業質問40件で厳格精度95.0%（文書RAG 72.5%）、オントロジー構築 約1週間→数時間、レポート生成 数営業日→数分。※コスト削減の金額は未確認 |
| 19 | [Agentic AI in Industry: Adoption Level and Deployment Barriers](papers/01-foundations/2605.14675-agentic-ai-in-industry-adoption-level-and-deployment.md) | [2605.14675](https://arxiv.org/abs/2605.14675) | 01 総論・導入フレームワーク | 12社16名の現場インタビュー調査。本番統合は Level 1（7社）〜3（1社）に留まり Level 4・5 はゼロ。「能力−展開検証ギャップ」（情報非対称性＋資格審査欠如）という診断軸を提示。ROIの定量主張はしていない点も誠実 |
| 20 | [Measuring Agents in Production](papers/09-deployment-evaluation-governance/2512.04123-measuring-agents-in-production.md) | [2512.04123](https://arxiv.org/abs/2512.04123) | 09 導入・運用・評価・ガバナンス | 本番/パイロット限定の調査86件＋事例20件（本番14件）に基づく実証。68%が人間の介入前に最大10ステップ、47%は5ステップ未満、75%が形式ベンチマークではなくA/B・フィードバック・本番監視に依存、等の現場標準を定量化 |
| 21 | [Efficient Benchmarking in Production: A Study of an Evolving LLM Agent](papers/09-deployment-evaluation-governance/2609.21267-efficient-benchmarking-in-production-a-study-of-an-evolving.md) | [2609.21267](https://arxiv.org/abs/2609.21267) | 09 導入・運用・評価・ガバナンス | 数万規模の月間アクティブユーザーを抱える本番分析エージェントで、難易度層化固定サブセット200問（完全実行の38.5%）により合格率MAE 1.03ポイントを達成し本番評価ワークフローへ展開。「評価コストと忠実度のトレードオフを選択可能にする」実務手法 |
| 22 | [Scaling Enterprise Agent Routing: Degradation, Diagnosis, and Recovery](papers/09-deployment-evaluation-governance/2606.17519-scaling-enterprise-agent-routing-degradation-cardiagnosis.md) | [2606.17519](https://arxiv.org/abs/2606.17519) | 09 導入・運用・評価・ガバナンス | 実運用カタログ110エージェント・584ツール、本番発話1,435件で、ツール数拡大に伴うルーティングF1低下（16〜23ポイント）を検索ギャップと混乱ギャップに分解。※ショートリスティング介入自体の本番展開は未確認（オフライン検証） |
| 23 | [Configurable Clinical Information Extraction with Agentic RAG: What Works, What Breaks, and Why](papers/07-healthcare-and-life-sciences/2606.19602-configurable-clinical-information-extraction-with-agentic.md) | [2606.19602](https://arxiv.org/abs/2606.19602) | 07 医療・ライフサイエンス | 病院FHIR基盤へデプロイし、後方視レジストリ99名・7,326値で医師検証の受容率96.5%、根拠のない抽出（ハルシネーション）0件。日時型・表型でエラーが集中することも定量的に提示 |
| 24 | [CLARITY: Clinical Assistant for Routing, Inference, and Triage](papers/07-healthcare-and-life-sciences/2510.02463-clarity-clinical-assistant-for-routing-inference-and-triage.md) | [2510.02463](https://arxiv.org/abs/2510.02463) | 07 医療・ライフサイエンス | 全国規模テレヘルスプラットフォームに統合したパイロットで55,856件の対話を実施。振り分け精度P@1 77%・R@3 96%、緊急判定は対話の7.4%。オフライン評価（医師アノテーション）とパイロットを併せた設計 |
| 25 | [From Benchmark to Bench: Can Agents Survive Real-World Drug Discovery?](papers/07-healthcare-and-life-sciences/2610.06411-from-benchmark-to-bench-can-agents-survive-real-world-drug.md) | [2610.06411](https://arxiv.org/abs/2610.06411) | 07 医療・ライフサイエンス | GSK・Sanofi・AstraZeneca の実創薬キャンペーン9件を後方視的に再演し、ブラインド評価の化学者がエージェント提案とホールドアウト化合物を区別できなかった。律速要因は生成ではなく予測モデルの精度と特定 |
| 26 | [Agentic AI for Commercial Insurance Underwriting with Adversarial Self-Critique](papers/08-finance-insurance-legal-public/2602.13213-agentic-ai-for-commercial-insurance-underwriting-with.md) | [2602.13213](https://arxiv.org/abs/2602.13213) | 08 金融・保険・法務・公共 | 専門家裁定済み500件の同一条件比較で、批判エージェント付きは精度92→96%（McNemar検定 p=0.003）、ハルシネーション率11.3→3.8%、処理時間の中央値120→20分。※オフライン評価であり本番導入は未確認 |
| 27 | [STRIDE: A Systematic Framework for Selecting AI Modalities -- Agentic AI, AI Assistants, or LLM Calls](papers/01-foundations/2512.02228-stride-a-systematic-framework-for-selecting-ai-modalities.md) | [2512.02228](https://arxiv.org/abs/2512.02228) | 01 総論・導入フレームワーク | 「いつエージェントにすべきでないか」を扱う選定フレームワーク。実世界タスク30件で正確性92.0%、過剰なエージェント導入の削減45.3%、専門家（SRE・法務）較正への参加も報告。※特定組織での本番運用は未確認 |
| 28 | [Building AI That Works: ESnet's Pragmatic Approach to AI-Driven Operational Excellence](papers/06-energy-infrastructure-mobility/2607.22948-building-ai-that-works-esnet-s-pragmatic-approach-to-ai.md) | [2607.22948](https://arxiv.org/abs/2607.22948) | 06 エネルギー・インフラ・交通 | ESnet NOC の ServiceNow 本番環境への6か月のテスト導入パイロット。NOCオペレータ7名中6名がチャットを自発採用、バージョン管理された「skills」でタスク手順を10手→4手に削減。※解決時間など業務効率の系統評価は今後の課題と明記 |
| 29 | [CausalPulse: An Industrial-Grade Neurosymbolic Multi-Agent Copilot for Causal Diagnostics in Smart Manufacturing](papers/05-manufacturing-supply-chain-logistics/2603.29755-causalpulse-an-industrial-grade-neurosymbolic-multi-agent.md) | [2603.29755](https://arxiv.org/abs/2603.29755) | 05 製造・サプライチェーン・物流 | Robert Bosch の製造工場へ展開中（OPC UA経由で現場データ取込）。ワークフロー成功率98.0〜98.73%の高さと、根本原因同定精度（precision 0.46 / recall 0.40）の低さを分離して報告する誠実さが特徴 |
| 30 | [Agentic AI Orchestration Framework for Spatial Intelligence: Supply Chain Deployment](papers/05-manufacturing-supply-chain-logistics/2610.34569-agentic-ai-orchestration-framework-for-spatial-intelligence.md) | [2610.34569](https://arxiv.org/abs/2610.34569) | 05 製造・サプライチェーン・物流 | 稼働中のサプライチェーン展開での3か月・3イテレーションPoC。未サポート主張−25%、ワークフロー時間−50%、意思決定レイテンシ−60%（ブロッキング承認込み）。※統制実験ではなく展開観測、絶対値は非開示と著者らが留保 |

### 領域別内訳

| 領域 | 件数 | 順位 |
|---|---:|---|
| 01 総論・導入フレームワーク | 2 | 19, 27 |
| 02 ソフトウェア開発・IT運用 | 4 | 3, 8, 11, 12 |
| 03 企業知識・文書・業務支援 | 4 | 13, 14, 17, 18 |
| 04 顧客対応・営業・コマース | 5 | 1, 2, 4, 5, 6 |
| 05 製造・サプライチェーン・物流 | 2 | 29, 30 |
| 06 エネルギー・インフラ・交通 | 3 | 7, 10, 28 |
| 07 医療・ライフサイエンス | 3 | 23, 24, 25 |
| 08 金融・保険・法務・公共 | 3 | 9, 16, 26 |
| 09 導入・運用・評価・ガバナンス | 3 | 20, 21, 22 |
| 10 小売業 | 1 | 15 |
| **合計** | **30** | |

### テーマ別の読み方

- **効果をA/Bテストで証明した本番事例**: 順位 1, 2, 4, 5, 6, 7
- **本番テレメトリ・実績件数で証明した事例**: 順位 3, 8, 9, 10, 11, 12, 15, 16
- **導入・運用の実務知見（測定とガバナンス）**: 順位 8, 19, 20, 21, 22, 28
- **本番導入前だが実データ・専門家評価で厳密に検証した事例**: 順位 23, 25, 26, 27, 29

### 次点（あと一歩で枠外だったもの）

領域上限や証跡の種類の違いで30件から外れたものの、読む価値の高い論文です。

- [BitsAI-Fix](papers/02-software-and-it-operations/2508.03487-bitsai-fix-llm-driven-approach-for-automated-lint-error.md)（[2508.03487](https://arxiv.org/abs/2508.03487)）— ByteDance本番で5,000人超のエンジニア支援・12,000件超の課題解決・修復精度約85%。lint領域に絞られ人間監督の形が未確認のため次点
- [PowerChain](papers/06-energy-infrastructure-mobility/2508.17094-powerchain-a-verifiable-agentic-ai-system-for-automating.md)（[2508.17094](https://arxiv.org/abs/2508.17094)）— 実ユーティリティ（VEC）のフィーダ実データで未見タスク30件のホールドアウト評価。本番導入は未確認のため次点
- [EHR-MCP](papers/07-healthcare-and-life-sciences/2509.15957-ehr-mcp-real-world-evaluation-of-clinical-information.md)（[2509.15957](https://arxiv.org/abs/2509.15957)）— 慶應義塾大学病院の運用中システム内での実環境評価。症例数が8人と小規模のため次点
- [IBM CUGA（From Benchmarks to Business Impact）](papers/09-deployment-evaluation-governance/2510.23856-from-benchmarks-to-business-impact-deploying-ibm-generalist.md)（[2510.23856](https://arxiv.org/abs/2510.23856)）— IBM BPOタレント獲得パイロット。業務効果（時間−約20分→2〜5分等）は予備的推定と明記されており次点
- [Flowr](papers/05-manufacturing-supply-chain-logistics/2604.05987-flowr-scaling-up-retail-supply-chain-operations-through.md)（[2604.05987](https://arxiv.org/abs/2604.05987)）— 大規模スーパーマーケットチェーンとのPoCで専門家評価4.7/5、ルート最適化16%改善。本番移行は未確認のため次点
- [FinRobot](papers/08-finance-insurance-legal-public/2506.01423-finrobot-generative-business-process-ai-agents-for.md)（[2506.01423](https://arxiv.org/abs/2506.01423)）— 履歴記録からワークフローを再構成し処理時間−40%・エラー率−94%と報告するが、継続的な本番運用の実績ではないため次点

※ 各論文の限界（標本規模、単一組織事例、試算と実測の区別など）はリンク先の各詳細ファイルの §8 に記載しています。特に順位10・14・22・26・27位については留保事項を一覧中にも明記しています。

## 論文リスト

<!-- PAPER-LIST:START -->
登録論文数: **77件**

### 01. 総論・導入フレームワーク (`01-foundations`、7件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | A Practical Guide to Agentic AI Transition in Organizations | Eranga Bandara 他 | [2602.10122](https://arxiv.org/abs/2602.10122) | [詳細](papers/01-foundations/2602.10122-a-practical-guide-to-agentic-ai-transition-in-organizations.md) |
| 2026 | A Reference Architecture for Integrating Agentic AI into Enterprise Software: Responsibilities, Interactions, and Variability | Mingqin Yu 他 | [2610.14818](https://arxiv.org/abs/2610.14818) | [詳細](papers/01-foundations/2610.14818-a-reference-architecture-for-integrating-agentic-ai-into.md) |
| 2026 | Agentic AI in Industry: Adoption Level and Deployment Barriers | Spyridon Alvanakis Apostolou 他 | [2605.14675](https://arxiv.org/abs/2605.14675) | [詳細](papers/01-foundations/2605.14675-agentic-ai-in-industry-adoption-level-and-deployment.md) |
| 2026 | Making Sense of AI Agents Hype: Adoption, Architectures, and Takeaways from Practitioners | Ruoyu Su 他 | [2604.00189](https://arxiv.org/abs/2604.00189) | [詳細](papers/01-foundations/2604.00189-making-sense-of-ai-agents-hype-adoption-architectures-and.md) |
| 2025 | Empowering Real-World: A Survey on the Technology, Practice, and Evaluation of LLM-driven Industry Agents | Yihong Tang 他 | [2510.17491](https://arxiv.org/abs/2510.17491) | [詳細](papers/01-foundations/2510.17491-empowering-real-world-a-survey-on-the-technology-practice.md) |
| 2025 | STRIDE: A Systematic Framework for Selecting AI Modalities -- Agentic AI, AI Assistants, or LLM Calls | Shubhi Asthana 他 | [2512.02228](https://arxiv.org/abs/2512.02228) | [詳細](papers/01-foundations/2512.02228-stride-a-systematic-framework-for-selecting-ai-modalities.md) |
| 2025 | Will Agents Replace Us? Perceptions of Autonomous Multi-Agent AI | Nikola Balic | [2506.02055](https://arxiv.org/abs/2506.02055) | [詳細](papers/01-foundations/2506.02055-will-agents-replace-us-perceptions-of-autonomous-multi-agent.md) |

### 02. ソフトウェア開発・IT運用 (`02-software-and-it-operations`、10件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | Building an Internal Coding Agent at Zup: Lessons and Open Questions | Gustavo Pinto 他 | [2604.09805](https://arxiv.org/abs/2604.09805) | [詳細](papers/02-software-and-it-operations/2604.09805-building-an-internal-coding-agent-at-zup-lessons-and-open.md) |
| 2026 | Catching Developers in the Flow: Low-Latency Agentic Program Repair at Google Scale | Celal Ziftci 他 | [2610.07289](https://arxiv.org/abs/2610.07289) | [詳細](papers/02-software-and-it-operations/2610.07289-catching-developers-in-the-flow-low-latency-agentic-program.md) |
| 2026 | Compose: Orchestrating Coding Agents for Large-Scale Multi-Repository Code Migrations | Pantazis Deligiannis 他 | [2612.06202](https://arxiv.org/abs/2612.06202) | [詳細](papers/02-software-and-it-operations/2612.06202-compose-orchestrating-coding-agents-for-large-scale-multi.md) |
| 2026 | Hybrid LLM-Deterministic Pipelines for Enterprise-Scale Code Migration at Bloomberg | Mario Corchero 他 | [2611.05457](https://arxiv.org/abs/2611.05457) | [詳細](papers/02-software-and-it-operations/2611.05457-hybrid-llm-deterministic-pipelines-for-enterprise-scale-code.md) |
| 2026 | Pomona: Continuous Code Quality Improvement via Small, Agentic Pull Requests at Bloomberg | David Williams 他 | [2606.06752](https://arxiv.org/abs/2606.06752) | [詳細](papers/02-software-and-it-operations/2606.06752-pomona-continuous-code-quality-improvement-via-small-agentic.md) |
| 2026 | Progressive Crystallization: Turning Agent Exploration into Deterministic, Lower-Cost Workflows in Production | Arun Malik | [2607.07052](https://arxiv.org/abs/2607.07052) | [詳細](papers/02-software-and-it-operations/2607.07052-progressive-crystallization-turning-agent-exploration-into.md) |
| 2026 | Rebuilding an Enterprise Software Development Lifecycle Around Coding Agents: An Industrial Experience Report from the London Specialty Insurance Market | Remo H. Jansen 他 | [2612.15607](https://arxiv.org/abs/2612.15607) | [詳細](papers/02-software-and-it-operations/2612.15607-rebuilding-an-enterprise-software-development-lifecycle.md) |
| 2026 | Shared Organizational Memory for Enterprise Coding Agents: System Design and Deployment Snapshot | Harsh Rao Dhanyamraju 他 | [2608.00122](https://arxiv.org/abs/2608.00122) | [詳細](papers/02-software-and-it-operations/2608.00122-shared-organizational-memory-for-enterprise-coding-agents.md) |
| 2025 | BitsAI-Fix: LLM-Driven Approach for Automated Lint Error Resolution in Practice | Yuanpeng Li 他 | [2508.03487](https://arxiv.org/abs/2508.03487) | [詳細](papers/02-software-and-it-operations/2508.03487-bitsai-fix-llm-driven-approach-for-automated-lint-error.md) |
| 2025 | LogSage: An LLM-Based Framework for CI/CD Failure Detection and Remediation with Industrial Validation | Weiyuan Xu 他 | [2506.03691](https://arxiv.org/abs/2506.03691) | [詳細](papers/02-software-and-it-operations/2506.03691-logsage-an-llm-based-framework-for-ci-cd-failure-detection.md) |

### 03. 企業知識・文書・業務支援 (`03-enterprise-knowledge-work`、7件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | GUIDE: Governed Unified Intelligence for Document-to-Artifact Generation in Enterprise Settings | Shivali Dalmia 他 | [2608.12133](https://arxiv.org/abs/2608.12133) | [詳細](papers/03-enterprise-knowledge-work/2608.12133-guide-governed-unified-intelligence-for-document-to-artifact.md) |
| 2026 | IDP Accelerator: Agentic Document Intelligence from Extraction to Compliance Validation | Md Mofijul Islam 他 | [2602.23481](https://arxiv.org/abs/2602.23481) | [詳細](papers/03-enterprise-knowledge-work/2602.23481-idp-accelerator-agentic-document-intelligence-from.md) |
| 2026 | IDP AutoOpt: Agent-Driven Optimization of Document Processing Pipeline Configurations | David Kaleko 他 | [2607.26075](https://arxiv.org/abs/2607.26075) | [詳細](papers/03-enterprise-knowledge-work/2607.26075-idp-autoopt-agent-driven-optimization-of-document-processing.md) |
| 2026 | MADP: A Multi-Agent Pipeline for Sustainable Document Processing with Human-in-the-Loop | Diego Gosmar 他 | [2605.17159](https://arxiv.org/abs/2605.17159) | [詳細](papers/03-enterprise-knowledge-work/2605.17159-madp-a-multi-agent-pipeline-for-sustainable-document.md) |
| 2026 | UniDataAgent: An Ontology-Grounded Agent for Enterprise Question-to-Report Automation | Yutai Duan 他 | [2609.27257](https://arxiv.org/abs/2609.27257) | [詳細](papers/03-enterprise-knowledge-work/2609.27257-unidataagent-an-ontology-grounded-agent-for-enterprise.md) |
| 2025 | E2E Process Automation Leveraging Generative AI and IDP-Based Automation Agent: A Case Study on Corporate Expense Processing | Cheonsu Jeong 他 | [2505.20733](https://arxiv.org/abs/2505.20733) | [詳細](papers/03-enterprise-knowledge-work/2505.20733-e2e-process-automation-leveraging-generative-ai-and-idp.md) |
| 2024 | Automating the Enterprise with Foundation Models | Michael Wornow 他 | [2405.03710](https://arxiv.org/abs/2405.03710) | [詳細](papers/03-enterprise-knowledge-work/2405.03710-automating-the-enterprise-with-foundation-models.md) |

### 04. 顧客対応・営業・コマース (`04-customer-and-commerce`、10件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | Bridging Search and CRM: Productionizing AI Product Research Agents for Customer Re-Engagement | Mandar Kulkarni 他 | [2608.18543](https://arxiv.org/abs/2608.18543) | [詳細](papers/04-customer-and-commerce/2608.18543-bridging-search-and-crm-productionizing-ai-product-research.md) |
| 2026 | Building Customer Support AI Agents at 100M-User Scale: An Evaluation-Driven Framework | Aman Gupta 他 | [2606.08867](https://arxiv.org/abs/2606.08867) | [詳細](papers/04-customer-and-commerce/2606.08867-building-customer-support-ai-agents-at-100m-user-scale-an.md) |
| 2026 | Learning Selective LLM Autonomy from Copilot Feedback in Enterprise Customer Support Workflows | Nikita Borovkov 他 | [2604.23855](https://arxiv.org/abs/2604.23855) | [詳細](papers/04-customer-and-commerce/2604.23855-learning-selective-llm-autonomy-from-copilot-feedback-in.md) |
| 2026 | Learning from Unreliable Operator References: Claim-Level Rewards for Customer Support Agents | Dmitrii Stoianov 他 | [2611.34341](https://arxiv.org/abs/2611.34341) | [詳細](papers/04-customer-and-commerce/2611.34341-learning-from-unreliable-operator-references-claim-level.md) |
| 2026 | Screen Before You Serve: Simulation for Production Customer Experience AI Agents at 140M Scale | Edesio Alcobaça 他 | [2609.30137](https://arxiv.org/abs/2609.30137) | [詳細](papers/04-customer-and-commerce/2609.30137-screen-before-you-serve-simulation-for-production-customer.md) |
| 2026 | Self-evolving Agentic Customer Support System at LinkedIn | Chih Hui Wang 他 | [2608.10224](https://arxiv.org/abs/2608.10224) | [詳細](papers/04-customer-and-commerce/2608.10224-self-evolving-agentic-customer-support-system-at-linkedin.md) |
| 2025 | CRMAgent: A Multi-Agent LLM System for E-Commerce CRM Message Template Generation | Yinzhu Quan 他 | [2507.08325](https://arxiv.org/abs/2507.08325) | [詳細](papers/04-customer-and-commerce/2507.08325-crmagent-a-multi-agent-llm-system-for-e-commerce-crm-message.md) |
| 2025 | Cloning a Conversational Voice AI Agent from Call Recording Datasets for Telesales | Krittanon Kaewtawee 他 | [2509.04871](https://arxiv.org/abs/2509.04871) | [詳細](papers/04-customer-and-commerce/2509.04871-cloning-a-conversational-voice-ai-agent-from-call-recording.md) |
| 2025 | MindFlow: Revolutionizing E-commerce Customer Support with Multimodal LLM Agents | Ming Gong 他 | [2507.05330](https://arxiv.org/abs/2507.05330) | [詳細](papers/04-customer-and-commerce/2507.05330-mindflow-revolutionizing-e-commerce-customer-support-with.md) |
| 2025 | NEMO-4-PAYPAL: Leveraging NVIDIA's Nemo Framework for empowering PayPal's Commerce Agent | Sudhanshu Garg 他 | [2512.21578](https://arxiv.org/abs/2512.21578) | [詳細](papers/04-customer-and-commerce/2512.21578-nemo-4-paypal-leveraging-nvidia-s-nemo-framework-for.md) |

### 05. 製造・サプライチェーン・物流 (`05-manufacturing-supply-chain-logistics`、9件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | AI Agentic Selective Laser Sintering Process Optimization | Peter Pak 他 | [2608.25928](https://arxiv.org/abs/2608.25928) | [詳細](papers/05-manufacturing-supply-chain-logistics/2608.25928-ai-agentic-selective-laser-sintering-process-optimization.md) |
| 2026 | Agentic AI Orchestration Framework for Spatial Intelligence: Supply Chain Deployment | Constantinos Papantoniou 他 | [2610.34569](https://arxiv.org/abs/2610.34569) | [詳細](papers/05-manufacturing-supply-chain-logistics/2610.34569-agentic-ai-orchestration-framework-for-spatial-intelligence.md) |
| 2026 | Agentic AI-enabled Semantic Commissioning of a Cognitive Digital Twin for Reconfigurable Manufacturing | Yangyang Liu 他 | [2609.09503](https://arxiv.org/abs/2609.09503) | [詳細](papers/05-manufacturing-supply-chain-logistics/2609.09503-agentic-ai-enabled-semantic-commissioning-of-a-cognitive.md) |
| 2026 | CausalPulse: An Industrial-Grade Neurosymbolic Multi-Agent Copilot for Causal Diagnostics in Smart Manufacturing | Chathurangi Shyalika 他 | [2603.29755](https://arxiv.org/abs/2603.29755) | [詳細](papers/05-manufacturing-supply-chain-logistics/2603.29755-causalpulse-an-industrial-grade-neurosymbolic-multi-agent.md) |
| 2026 | Flowr -- Scaling Up Retail Supply Chain Operations Through Agentic AI in Large Scale Supermarket Chains | Eranga Bandara 他 | [2604.05987](https://arxiv.org/abs/2604.05987) | [詳細](papers/05-manufacturing-supply-chain-logistics/2604.05987-flowr-scaling-up-retail-supply-chain-operations-through.md) |
| 2025 | Human-AI Co-Embodied Intelligence for Scientific Experimentation and Manufacturing | Xinyi Lin 他 | [2511.02071](https://arxiv.org/abs/2511.02071) | [詳細](papers/05-manufacturing-supply-chain-logistics/2511.02071-human-ai-co-embodied-intelligence-for-scientific.md) |
| 2025 | Hybrid Agentic AI and Multi-Agent Systems in Smart Manufacturing | Mojtaba A. Farahani 他 | [2511.18258](https://arxiv.org/abs/2511.18258) | [詳細](papers/05-manufacturing-supply-chain-logistics/2511.18258-hybrid-agentic-ai-and-multi-agent-systems-in-smart.md) |
| 2025 | IM-Chat: A Multi-agent LLM Framework Integrating Tool-Calling and Diffusion Modeling for Knowledge Transfer in Injection Molding Industry | Junhyeong Lee 他 | [2507.15268](https://arxiv.org/abs/2507.15268) | [詳細](papers/05-manufacturing-supply-chain-logistics/2507.15268-im-chat-a-multi-agent-llm-framework-integrating-tool-calling.md) |
| 2024 | A Large Language Model-based multi-agent manufacturing system for intelligent shopfloor | Zhen Zhao 他 | [2405.16887](https://arxiv.org/abs/2405.16887) | [詳細](papers/05-manufacturing-supply-chain-logistics/2405.16887-a-large-language-model-based-multi-agent-manufacturing.md) |

### 06. エネルギー・インフラ・交通 (`06-energy-infrastructure-mobility`、9件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | Aether: Network Validation Using Agentic AI and Digital Twin | Jordan Auge 他 | [2604.18233](https://arxiv.org/abs/2604.18233) | [詳細](papers/06-energy-infrastructure-mobility/2604.18233-aether-network-validation-using-agentic-ai-and-digital-twin.md) |
| 2026 | Autonomous Incident Resolution at Hyperscale: An Agentic AI Architecture for Network Operations | Arun Malik | [2606.09122](https://arxiv.org/abs/2606.09122) | [詳細](papers/06-energy-infrastructure-mobility/2606.09122-autonomous-incident-resolution-at-hyperscale-an-agentic-ai.md) |
| 2026 | Building AI That Works: ESnet's Pragmatic Approach to AI-Driven Operational Excellence | Bin Dong 他 | [2607.22948](https://arxiv.org/abs/2607.22948) | [詳細](papers/06-energy-infrastructure-mobility/2607.22948-building-ai-that-works-esnet-s-pragmatic-approach-to-ai.md) |
| 2026 | Closed-Loop LLM Co-Pilots for Digital Agriculture | Serge Kernbach | [2608.09949](https://arxiv.org/abs/2608.09949) | [詳細](papers/06-energy-infrastructure-mobility/2608.09949-closed-loop-llm-co-pilots-for-digital-agriculture.md) |
| 2026 | Coordinated Control of Multiple Construction Machines Using LLM-Generated Behavior Trees with Flag-Based Synchronization | Akinosuke Tsutsumi 他 | [2602.01041](https://arxiv.org/abs/2602.01041) | [詳細](papers/06-energy-infrastructure-mobility/2602.01041-coordinated-control-of-multiple-construction-machines-using.md) |
| 2026 | Deploying and Evaluating a Smart-Agriculture Agentic Engine for Full-Season Soybean Farm Operations | Ao Qu 他 | [2609.00106](https://arxiv.org/abs/2609.00106) | [詳細](papers/06-energy-infrastructure-mobility/2609.00106-deploying-and-evaluating-a-smart-agriculture-agentic-engine.md) |
| 2026 | Narrow and Deep: An Ontology Tower as the Knowledge of an LLM Agent for an Industrial Equipment System | Younghwan Joo 他 | [2610.11768](https://arxiv.org/abs/2610.11768) | [詳細](papers/06-energy-infrastructure-mobility/2610.11768-narrow-and-deep-an-ontology-tower-as-the-knowledge-of-an-llm.md) |
| 2025 | PowerChain: A Verifiable Agentic AI System for Automating Distribution Grid Analyses | Emmanuel O. Badmus 他 | [2508.17094](https://arxiv.org/abs/2508.17094) | [詳細](papers/06-energy-infrastructure-mobility/2508.17094-powerchain-a-verifiable-agentic-ai-system-for-automating.md) |
| 2025 | Traffic-R1: Reinforced LLMs Bring Human-Like Reasoning to Traffic Signal Control Systems | Xingchen Zou 他 | [2508.02344](https://arxiv.org/abs/2508.02344) | [詳細](papers/06-energy-infrastructure-mobility/2508.02344-traffic-r1-reinforced-llms-bring-human-like-reasoning-to.md) |

### 07. 医療・ライフサイエンス (`07-healthcare-and-life-sciences`、9件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | Configurable Clinical Information Extraction with Agentic RAG: What Works, What Breaks, and Why | Osman Alperen Çinar-Koraş 他 | [2606.19602](https://arxiv.org/abs/2606.19602) | [詳細](papers/07-healthcare-and-life-sciences/2606.19602-configurable-clinical-information-extraction-with-agentic.md) |
| 2026 | DR. INFO at the Point of Care: A Prospective Pilot Study of Physician-Perceived Value of an Agentic AI Clinical Assistant | Rogerio Corga Da Silva 他 | [2604.16346](https://arxiv.org/abs/2604.16346) | [詳細](papers/07-healthcare-and-life-sciences/2604.16346-dr-info-at-the-point-of-care-a-prospective-pilot-study-of.md) |
| 2026 | Designing a Robust LLM-Based Evaluation System for Agentic AI in Drug Discovery Through Human Alignment | Emma Granqvist 他 | [2608.21057](https://arxiv.org/abs/2608.21057) | [詳細](papers/07-healthcare-and-life-sciences/2608.21057-designing-a-robust-llm-based-evaluation-system-for-agentic.md) |
| 2026 | From Benchmark to Bench: Can Agents Survive Real-World Drug Discovery? | Pierre Llompart 他 | [2610.06411](https://arxiv.org/abs/2610.06411) | [詳細](papers/07-healthcare-and-life-sciences/2610.06411-from-benchmark-to-bench-can-agents-survive-real-world-drug.md) |
| 2026 | VirtualTrialHarness: Coordinating Agentic Operationalization of Virtual Trial Protocols Across Complex Clinical Schemas | Pengze Li 他 | [2611.05551](https://arxiv.org/abs/2611.05551) | [詳細](papers/07-healthcare-and-life-sciences/2611.05551-virtualtrialharness-coordinating-agentic-operationalization.md) |
| 2025 | A Field Guide to Deploying AI Agents in Clinical Practice | Jack Gallifant 他 | [2509.26153](https://arxiv.org/abs/2509.26153) | [詳細](papers/07-healthcare-and-life-sciences/2509.26153-a-field-guide-to-deploying-ai-agents-in-clinical-practice.md) |
| 2025 | CLARITY: Clinical Assistant for Routing, Inference, and Triage | Vladimir Shaposhnikov 他 | [2510.02463](https://arxiv.org/abs/2510.02463) | [詳細](papers/07-healthcare-and-life-sciences/2510.02463-clarity-clinical-assistant-for-routing-inference-and-triage.md) |
| 2025 | DiscoVerse: Multi-Agent Pharmaceutical Co-Scientist for Traceable Drug Discovery and Reverse Translation | Xiaochen Zheng 他 | [2511.18259](https://arxiv.org/abs/2511.18259) | [詳細](papers/07-healthcare-and-life-sciences/2511.18259-discoverse-multi-agent-pharmaceutical-co-scientist-for.md) |
| 2025 | EHR-MCP: Real-world Evaluation of Clinical Information Retrieval by Large Language Models via Model Context Protocol | Kanato Masayoshi 他 | [2509.15957](https://arxiv.org/abs/2509.15957) | [詳細](papers/07-healthcare-and-life-sciences/2509.15957-ehr-mcp-real-world-evaluation-of-clinical-information.md) |

### 08. 金融・保険・法務・公共 (`08-finance-insurance-legal-public`、9件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | Agent Security Meets Regulatory Reality -- A Practitioner Systematization of Autonomous-Agent Threats and Controls in Regulated Financial Systems | Krishna Mohan Guda Nagavenkata Srinivasa 他 | [2606.29142](https://arxiv.org/abs/2606.29142) | [詳細](papers/08-finance-insurance-legal-public/2606.29142-agent-security-meets-regulatory-reality-a-practitioner.md) |
| 2026 | Agentic AI for Commercial Insurance Underwriting with Adversarial Self-Critique | Joyjit Roy 他 | [2602.13213](https://arxiv.org/abs/2602.13213) | [詳細](papers/08-finance-insurance-legal-public/2602.13213-agentic-ai-for-commercial-insurance-underwriting-with.md) |
| 2025 | Agentic AI for Financial Crime Compliance | Henrik Axelsen 他 | [2509.13137](https://arxiv.org/abs/2509.13137) | [詳細](papers/08-finance-insurance-legal-public/2509.13137-agentic-ai-for-financial-crime-compliance.md) |
| 2025 | AuditAgent: Expert-Guided Multi-Agent Reasoning for Cross-Document Fraudulent Evidence Discovery | Songran Bai 他 | [2510.00156](https://arxiv.org/abs/2510.00156) | [詳細](papers/08-finance-insurance-legal-public/2510.00156-auditagent-expert-guided-multi-agent-reasoning-for-cross.md) |
| 2025 | Banking Done Right: Redefining Retail Banking with Language-Centric AI | Xin Jie Chua 他 | [2510.07645](https://arxiv.org/abs/2510.07645) | [詳細](papers/08-finance-insurance-legal-public/2510.07645-banking-done-right-redefining-retail-banking-with-language.md) |
| 2025 | Compliance Brain Assistant: Conversational Agentic AI for Assisting Compliance Tasks in Enterprise Environments | Shitong Zhu 他 | [2507.17289](https://arxiv.org/abs/2507.17289) | [詳細](papers/08-finance-insurance-legal-public/2507.17289-compliance-brain-assistant-conversational-agentic-ai-for.md) |
| 2025 | FinRobot: Generative Business Process AI Agents for Enterprise Resource Planning in Finance | Hongyang Yang 他 | [2506.01423](https://arxiv.org/abs/2506.01423) | [詳細](papers/08-finance-insurance-legal-public/2506.01423-finrobot-generative-business-process-ai-agents-for.md) |
| 2025 | Structuring the Unstructured: A Multi-Agent System for Extracting and Querying Financial KPIs and Guidance | Chanyeol Choi 他 | [2505.19197](https://arxiv.org/abs/2505.19197) | [詳細](papers/08-finance-insurance-legal-public/2505.19197-structuring-the-unstructured-a-multi-agent-system-for.md) |
| 2024 | LAW: Legal Agentic Workflows for Custody and Fund Services Contracts | William Watson 他 | [2412.11063](https://arxiv.org/abs/2412.11063) | [詳細](papers/08-finance-insurance-legal-public/2412.11063-law-legal-agentic-workflows-for-custody-and-fund-services.md) |

### 09. 導入・運用・評価・ガバナンス (`09-deployment-evaluation-governance`、6件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | Efficient Benchmarking in Production: A Study of an Evolving LLM Agent | Yining She 他 | [2609.21267](https://arxiv.org/abs/2609.21267) | [詳細](papers/09-deployment-evaluation-governance/2609.21267-efficient-benchmarking-in-production-a-study-of-an-evolving.md) |
| 2026 | Governance by Design: Architecting Agentic AI for Organizational Learning and Scalable Autonomy | Nelly Dux 他 | [2605.20210](https://arxiv.org/abs/2605.20210) | [詳細](papers/09-deployment-evaluation-governance/2605.20210-governance-by-design-architecting-agentic-ai-for.md) |
| 2026 | Scaling Enterprise Agent Routing: Degradation, Diagnosis, and Recovery | Kellen Gillespie 他 | [2606.17519](https://arxiv.org/abs/2606.17519) | [詳細](papers/09-deployment-evaluation-governance/2606.17519-scaling-enterprise-agent-routing-degradation-cardiagnosis.md) |
| 2025 | Continuous Benchmark Generation for Evaluating Enterprise-scale LLM Agents | Divyanshu Saxena 他 | [2511.10049](https://arxiv.org/abs/2511.10049) | [詳細](papers/09-deployment-evaluation-governance/2511.10049-continuous-benchmark-generation-for-evaluating-enterprise.md) |
| 2025 | From Benchmarks to Business Impact: Deploying IBM Generalist Agent in Enterprise Production | Segev Shlomov 他 | [2510.23856](https://arxiv.org/abs/2510.23856) | [詳細](papers/09-deployment-evaluation-governance/2510.23856-from-benchmarks-to-business-impact-deploying-ibm-generalist.md) |
| 2025 | Measuring Agents in Production | Melissa Z. Pan 他 | [2512.04123](https://arxiv.org/abs/2512.04123) | [詳細](papers/09-deployment-evaluation-governance/2512.04123-measuring-agents-in-production.md) |

### 10. 小売業 (`10-retail`、1件)

| 年 | タイトル | 著者 | arXiv ID | 詳細 |
|---|---|---|---|---|
| 2026 | Lines and Ladders: A Context-Aware Multi-Agent Framework for Large-Scale Retail Price Taxonomy | Ravi Teja Chunduri 他 | [2608.12674](https://arxiv.org/abs/2608.12674) | [詳細](papers/10-retail/2608.12674-lines-and-ladders-a-context-aware-multi-agent-framework-for.md) |
<!-- PAPER-LIST:END -->

## 管理・更新方法

論文を追加する場合は [templates/paper.md](templates/paper.md) をもとに `papers/<domain>/<arxiv-id>-<english-slug>.md` を作成し、以下のスクリプトで `papers/index.yaml` と本 README の論文リストを更新・検証します。

```bash
python3 scripts/build_index.py
python3 scripts/validate.py
```
