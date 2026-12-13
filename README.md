# Agentic AI for Industry Paper Investigation

**Agentic AI の産業利用に絞った** arXiv 論文のみ（オープンアクセス）を調査し、要約を整理・蓄積するリポジトリ。
本リポジトリは LLM（Claude Code / OpenCode 等）が参照・編集することを前提として設計されている。指示の正は `AGENTS.md`。

## 使い方

### 1. OpenCode で並列調査する（推奨）

このディレクトリを OpenCode で開き、メインセッションで次のコマンドを実行します。

```text
/agentic-investigate 5
```

- 引数は「1領域あたりの目標件数」です。省略した場合は `5` になります。
- 10領域あるため、目標の合計は「引数 × 10」件です（`5` なら最大50件を目標としますが、
  採用基準での却下や重複排除により、実際の登録件数は少なくなることがあります）。
- 例：1領域2件なら `/agentic-investigate 2`、1領域10件なら `/agentic-investigate 10` です。
- 処理の流れは、Scout（候補探索）→ Researcher（執筆）→ Verifier（検証）→ 集約です。
  詳細な役割分担と Wave 構成は `docs/execution.md` を参照してください。

### 2. 集約・検証だけを再実行する

論文ファイルを追加・修正した後に、一覧と検証をやり直す場合は次を実行します。

```text
/agentic-aggregate
```

OpenCode を使わない場合は、同じ処理を次のコマンドでも実行できます。

```bash
python3 scripts/build_index.py   # papers/index.yaml と本ファイルの論文リストを再生成
python3 scripts/validate.py      # 必須項目・重複・領域とパスの一貫性を検証
```

`papers/index.yaml` と「論文リスト」（`<!-- PAPER-LIST -->` マーカー間）は生成物のため、手編集しません。

### 3. 論文を1件だけ手動で追加する

手順の正は `docs/workflow.md` です。要点は次のとおりです。

1. `docs/inclusion-criteria.md` の採用基準で、産業利用の論文か確認する。
2. arXiv の abs ページでID・タイトル・著者・年を取得し、重複を確認する。
3. `docs/taxonomy.md` で `domain` と `industry` を決め、`templates/paper.md` をコピーして
   `papers/<domain>/<arxiv-id>-<english-slug>.md` を作成する。
4. `python3 scripts/build_index.py` と `python3 scripts/validate.py` を実行する。

## 対象範囲

- Agentic AI（複数ステップの計画・ツール利用・環境/システム操作・検証を行う LLM エージェント）の
  **産業利用が主テーマ**の論文のみ。汎用エージェントの能力・ベンチマーク論文は、
  産業現場・業務文脈での検証や事例が確認できない限り対象外（詳細は `docs/inclusion-criteria.md`）。
- 発行元は **arXiv のみ**。arXiv 以外（会議・ジャーナル・ブログ等）は対象外。
- PDF 本体は同梱せず、arXiv ページへのリンクと要約のみを記録する。
- 汎用の運用・ライフサイクル管理（AgentOps / LLMOps / MLOps）が主テーマの論文は、
  姉妹リポジトリ `../mlops-paper-investigation` で扱う。

## 領域（primary domain）

論文は対象とする産業業務・現場課題ごとに10領域に分類する。定義・境界例・決定規則は `docs/taxonomy.md`。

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
| `10-retail` | 小売業 |

各論文は frontmatter の `industry` フィールドにも対象産業を1つ記録する（横断研究は `cross-industry`）。

## 調査の実行方法

OpenCode では `/agentic-investigate <1領域あたりの目標件数>`（例：`/agentic-investigate 5`）で、
Subagent を最大限並列化した調査を実行する。
役割分担・Wave 構成・書き込み権限は `docs/execution.md`、
検証と一覧更新は `/agentic-aggregate` コマンドを参照。

## Best Paper 30（選りすぐり30件）

登録論文77件から、産業現場での実証の強さで選んだ30件。選定基準は (1) 現場証跡（本番運用・現場調査・パイロット・実企業データ／専門家評価）、
(2) 定量的な業務指標（オンラインA/Bテスト、本番テレメトリ、時間・コスト・正確性の比較、利用規模）、
(3) 運用知見の具体性（連携システム・人間監督の設計・失敗モード）、(4) 全10領域からの選出。
数値・導入状況は各詳細ファイルに転記された確認範囲に基づき、試算と実測を区別する。次点・留保事項の詳細は
[BEST_PAPERS_30.md](BEST_PAPERS_30.md) を参照。

| 順位 | 論文 | 領域 | arXiv | 選定理由 |
|---:|---|---|---|---|
| 1 | [Building Customer Support AI Agents at 100M-User Scale](papers/04-customer-and-commerce/2606.08867-building-customer-support-ai-agents-at-100m-user-scale-an.md) | 04 | [2606.08867](https://arxiv.org/abs/2606.08867) | 5つの本番展開＋大規模A/Bテスト（tNPS +37ポイント、セルフサービス率 +29ポイント、従来エージェント版比） |
| 2 | [Learning from Unreliable Operator References: Claim-Level Rewards for Customer Support Agents](papers/04-customer-and-commerce/2611.34341-learning-from-unreliable-operator-references-claim-level.md) | 04 | [2611.34341](https://arxiv.org/abs/2611.34341) | 本番ランダム化A/B（自動化率63.3→80.8%、オペレータ時間−30.4%、エラー25.9→9.3%） |
| 3 | [Catching Developers in the Flow: Low-Latency Agentic Program Repair at Google Scale](papers/02-software-and-it-operations/2610.07289-catching-developers-in-the-flow-low-latency-agentic-program.md) | 02 | [2610.07289](https://arxiv.org/abs/2610.07289) | Google全体展開（295,508件へ提案・28,554件適用、手動評価67.18%、テレメトリ＋インタビュー） |
| 4 | [Self-evolving Agentic Customer Support System at LinkedIn](papers/04-customer-and-commerce/2608.10224-self-evolving-agentic-customer-support-system-at-linkedin.md) | 04 | [2608.10224](https://arxiv.org/abs/2608.10224) | 本番トラフィック2週間ランダム化A/B（ルーティング精度38.2→68.8%） |
| 5 | [Screen Before You Serve: Simulation for Production Customer Experience AI Agents at 140M Scale](papers/04-customer-and-commerce/2609.30137-screen-before-you-serve-simulation-for-production-customer.md) | 04 | [2609.30137](https://arxiv.org/abs/2609.30137) | Nubank本番4版でシミュレーション順位と本番順位の相関を確認しライブA/Bへ（SSR +4.90、tNPS +36.69ポイント） |
| 6 | [Learning Selective LLM Autonomy from Copilot Feedback in Enterprise Customer Support Workflows](papers/04-customer-and-commerce/2604.23855-learning-selective-llm-autonomy-from-copilot-feedback-in.md) | 04 | [2604.23855](https://arxiv.org/abs/2604.23855) | 本番A/Bで対応時間227→139秒（−39%）・品質低下なし・45%完全自動化 |
| 7 | [Traffic-R1: Reinforced LLMs Bring Human-Like Reasoning to Traffic Signal Control Systems](papers/06-energy-infrastructure-mobility/2508.02344-traffic-r1-reinforced-llms-bring-human-like-reasoning-to.md) | 06 | [2508.02344](https://arxiv.org/abs/2508.02344) | 都市10交差点に実配備（1日55,000人超へ影響）、6週A/Bで平均キュー−9.3% |
| 8 | [Progressive Crystallization: Turning Agent Exploration into Deterministic, Lower-Cost Workflows in Production](papers/02-software-and-it-operations/2607.07052-progressive-crystallization-turning-agent-exploration-into.md) | 02 | [2607.07052](https://arxiv.org/abs/2607.07052) | Microsoft Azure Networking本番8か月（コスト/件−70%超、90%超自律解決、数時間→数分） |
| 9 | [Banking Done Right: Redefining Retail Banking with Language-Centric AI](papers/08-finance-insurance-legal-public/2510.07645-banking-done-right-redefining-retail-banking-with-language.md) | 08 | [2510.07645](https://arxiv.org/abs/2510.07645) | 規制認可AIネイティブ銀行の本番導入（50,000人超、月80,000取引、ハルシネーション1.5%未満） |
| 10 | [Autonomous Incident Resolution at Hyperscale: An Agentic AI Architecture for Network Operations](papers/06-energy-infrastructure-mobility/2606.09122-autonomous-incident-resolution-at-hyperscale-an-agentic-ai.md) | 06 | [2606.09122](https://arxiv.org/abs/2606.09122) | 本番ネットワーク運用への導入済み（自律解決90%超、解決時間2桁改善、誤修復5%未満）。※規模・期間の詳細は未確認 |
| 11 | [LogSage: An LLM-Based Framework for CI/CD Failure Detection and Remediation with Industrial Validation](papers/02-software-and-it-operations/2506.03691-logsage-an-llm-based-framework-for-ci-cd-failure-detection.md) | 02 | [2506.03691](https://arxiv.org/abs/2506.03691) | ByteDance1年本番・107万回超の実行（精度80%超）、ベンチマーク精度98%超 |
| 12 | [Hybrid LLM-Deterministic Pipelines for Enterprise-Scale Code Migration at Bloomberg](papers/02-software-and-it-operations/2611.05457-hybrid-llm-deterministic-pipelines-for-enterprise-scale-code.md) | 02 | [2611.05457](https://arxiv.org/abs/2611.05457) | 実キャンペーン2,333件PRから729件移行完了。律速はレビューコストと分析 |
| 13 | [IDP AutoOpt: Agent-Driven Optimization of Document Processing Pipeline Configurations](papers/03-enterprise-knowledge-work/2607.26075-idp-autoopt-agent-driven-optimization-of-document-processing.md) | 03 | [2607.26075](https://arxiv.org/abs/2607.26075) | 本番展開で専門家を上回る精度88.0%（人間81.6%）を4.6倍低コストで達成 |
| 14 | [IDP Accelerator: Agentic Document Intelligence from Extraction to Compliance Validation](papers/03-enterprise-knowledge-work/2602.23481-idp-accelerator-agentic-document-intelligence-from.md) | 03 | [2602.23481](https://arxiv.org/abs/2602.23481) | 複数産業展開＋医療プロバイダ本番（精度94→98%、コスト−77%）。※一部は外部事例引用由来 |
| 15 | [Lines and Ladders: A Context-Aware Multi-Agent Framework for Large-Scale Retail Price Taxonomy](papers/10-retail/2608.12674-lines-and-ladders-a-context-aware-multi-agent-framework-for.md) | 10 | [2608.12674](https://arxiv.org/abs/2608.12674) | Walmart本番価格ガバナンス（約100万アイテム、Lines F1 0.83、専門家監査で精度>90%） |
| 16 | [Agent Security Meets Regulatory Reality](papers/08-finance-insurance-legal-public/2606.29142-agent-security-meets-regulatory-reality-a-practitioner.md) | 08 | [2606.29142](https://arxiv.org/abs/2606.29142) | 信用KYC本番で4/5が当日解決（導入前2〜3日）。否定的結果まで報告 |
| 17 | [MADP: A Multi-Agent Pipeline for Sustainable Document Processing with Human-in-the-Loop](papers/03-enterprise-knowledge-work/2605.17159-madp-a-multi-agent-pipeline-for-sustainable-document.md) | 03 | [2605.17159](https://arxiv.org/abs/2605.17159) | 本番955件実文書で97.0%自動完結、アブレーション60.0→98.5%。※削減率は試算と明記 |
| 18 | [UniDataAgent: An Ontology-Grounded Agent for Enterprise Question-to-Report Automation](papers/03-enterprise-knowledge-work/2609.27257-unidataagent-an-ontology-grounded-agent-for-enterprise.md) | 03 | [2609.27257](https://arxiv.org/abs/2609.27257) | 中国聯通導入済み。実質問40件で厳格精度95.0%（文書RAG72.5%）、数日→数分のレポート生成 |
| 19 | [Agentic AI in Industry: Adoption Level and Deployment Barriers](papers/01-foundations/2605.14675-agentic-ai-in-industry-adoption-level-and-deployment.md) | 01 | [2605.14675](https://arxiv.org/abs/2605.14675) | 12社現場調査。本番統合はLevel 1〜3に留まる「能力−展開検証ギャップ」を実証 |
| 20 | [Measuring Agents in Production](papers/09-deployment-evaluation-governance/2512.04123-measuring-agents-in-production.md) | 09 | [2512.04123](https://arxiv.org/abs/2512.04123) | 本番/パイロット限定86件＋事例20件で現場の評価・運用実態を定量化 |
| 21 | [Efficient Benchmarking in Production: A Study of an Evolving LLM Agent](papers/09-deployment-evaluation-governance/2609.21267-efficient-benchmarking-in-production-a-study-of-an-evolving.md) | 09 | [2609.21267](https://arxiv.org/abs/2609.21267) | 本番分析エージェントで200問によりMAE 1.03ポイントを達成し評価ワークフローへ展開 |
| 22 | [Scaling Enterprise Agent Routing: Degradation, Diagnosis, and Recovery](papers/09-deployment-evaluation-governance/2606.17519-scaling-enterprise-agent-routing-degradation-cardiagnosis.md) | 09 | [2606.17519](https://arxiv.org/abs/2606.17519) | 実運用584ツール・本発話1,435件でルーティング劣化16〜23ポイントを分解。※介入自体はオフライン検証 |
| 23 | [Configurable Clinical Information Extraction with Agentic RAG: What Works, What Breaks, and Why](papers/07-healthcare-and-life-sciences/2606.19602-configurable-clinical-information-extraction-with-agentic.md) | 07 | [2606.19602](https://arxiv.org/abs/2606.19602) | 病院FHIR実環境で医師検証受容率96.5%（7,326値）、根拠のない抽出0件 |
| 24 | [CLARITY: Clinical Assistant for Routing, Inference, and Triage](papers/07-healthcare-and-life-sciences/2510.02463-clarity-clinical-assistant-for-routing-inference-and-triage.md) | 07 | [2510.02463](https://arxiv.org/abs/2510.02463) | テレヘルス統合パイロット55,856対話（振り分けP@1 77%、緊急判定7.4%） |
| 25 | [From Benchmark to Bench: Can Agents Survive Real-World Drug Discovery?](papers/07-healthcare-and-life-sciences/2610.06411-from-benchmark-to-bench-can-agents-survive-real-world-drug.md) | 07 | [2610.06411](https://arxiv.org/abs/2610.06411) | 製薬3社9キャンペーン再演で、専門家がエージェント提案と実化合物を区別不能 |
| 26 | [Agentic AI for Commercial Insurance Underwriting with Adversarial Self-Critique](papers/08-finance-insurance-legal-public/2602.13213-agentic-ai-for-commercial-insurance-underwriting-with.md) | 08 | [2602.13213](https://arxiv.org/abs/2602.13213) | 専門家裁定500件で精度92→96%、幻覚率11.3→3.8%、120→20分。※本番導入は未確認のオフライン評価 |
| 27 | [STRIDE: A Systematic Framework for Selecting AI Modalities](papers/01-foundations/2512.02228-stride-a-systematic-framework-for-selecting-ai-modalities.md) | 01 | [2512.02228](https://arxiv.org/abs/2512.02228) | 実世界30タスクで選択正確性92.0%、過剰導入削減45.3%、専門家較正あり。※本番運用は未確認 |
| 28 | [Building AI That Works: ESnet's Pragmatic Approach to AI-Driven Operational Excellence](papers/06-energy-infrastructure-mobility/2607.22948-building-ai-that-works-esnet-s-pragmatic-approach-to-ai.md) | 06 | [2607.22948](https://arxiv.org/abs/2607.22948) | NOC現場の6か月テスト導入パイロット（オペレータ6/7が自発採用） |
| 29 | [CausalPulse: An Industrial-Grade Neurosymbolic Multi-Agent Copilot for Causal Diagnostics in Smart Manufacturing](papers/05-manufacturing-supply-chain-logistics/2603.29755-causalpulse-an-industrial-grade-neurosymbolic-multi-agent.md) | 05 | [2603.29755](https://arxiv.org/abs/2603.29755) | Bosch工場展開中。ワークフロー成功率98%台と原因同定精度（precision 0.46）の低さを分離報告 |
| 30 | [Agentic AI Orchestration Framework for Spatial Intelligence: Supply Chain Deployment](papers/05-manufacturing-supply-chain-logistics/2610.34569-agentic-ai-orchestration-framework-for-spatial-intelligence.md) | 05 | [2610.34569](https://arxiv.org/abs/2610.34569) | 稼働中サプライチェーンでの3か月PoC（時間−50%、意思決定−60%）。※統制実験ではなく展開観測 |

領域別内訳: 01:2 / 02:4 / 03:4 / 04:5 / 05:2 / 06:3 / 07:3 / 08:3 / 09:3 / 10:1 = 30件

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
