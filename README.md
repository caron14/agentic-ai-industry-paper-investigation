# Agentic AI for Industry Paper Investigation

This repository investigates arXiv papers focused on the **industrial use** of Agentic AI, and organizes summaries, adoption status, and operational findings by domain.

## Inclusion Policy

- **Scope**: Studies that apply, deploy, and evaluate LLM-based agents (Agentic AI) performing multi-step planning, tool use, operation of external systems, and verification in real enterprise work and industrial settings.
- **Out of scope**: Papers limited to comparing general agent capabilities or proposing benchmarks with no confirmable industrial context, and general MLOps / AgentOps-oriented papers not tied to a specific industry.
- **Sources and licensing**: Only **arXiv papers** that anyone can reference are eligible; PDFs themselves are not stored, and only links to arXiv pages and investigation notes are collected.

## Classification (10 domains)

Papers are classified into the following 10 domains according to the industrial work and field problem they primarily address. Each paper file's frontmatter also records the target industry (`industry`; `cross-industry` for cross-industry research).

| Directory | Domain |
|---|---|
| `01-foundations` | Foundations and Adoption Frameworks |
| `02-software-and-it-operations` | Software Development and IT Operations |
| `03-enterprise-knowledge-work` | Enterprise Knowledge, Documents, and Business Support |
| `04-customer-and-commerce` | Customer Support, Sales, and Commerce |
| `05-manufacturing-supply-chain-logistics` | Manufacturing, Supply Chain, and Logistics |
| `06-energy-infrastructure-mobility` | Energy, Infrastructure, and Mobility |
| `07-healthcare-and-life-sciences` | Healthcare and Life Sciences |
| `08-finance-insurance-legal-public` | Finance, Insurance, Legal, and Public Sector |
| `09-deployment-evaluation-governance` | Deployment, Operations, Evaluation, and Governance |
| `10-retail` | Retail |

## Best Paper 30 (30 Notable Papers)

These are 30 papers selected from the 77 registered papers based primarily on the strength of their evidence from industrial settings.

### Selection criteria

1. **Strength of field evidence**: presence of production operation (`production-deployment`), field studies (`field-study`), pilots, real company data, and expert evaluation
2. **Quantitative business metrics**: online A/B tests, production telemetry, baseline comparisons of processing time, cost, and accuracy, and scale of use (number of cases and users)
3. **Specificity of operational findings**: whether integration systems, human oversight (HITL) design, failure modes, and negative results are reported
4. **Domain coverage**: selected from all 10 domains (guideline: at most 5 papers per domain; `10-retail` has only 1 registered paper, so 1 paper)

The rankings are an indication of the strength of evidence and are not based on citation counts or external evaluations. All papers are arXiv preprints (and may not yet have been peer reviewed), and the numbers and deployment status are based on what could be confirmed in the papers (estimates and projections are distinguished from measured values).

### List (in order of strongest evidence)

| Rank | Paper | arXiv | Domain | Reason for selection |
|---:|---|---|---|---|
| 1 | [Building Customer Support AI Agents at 100M-User Scale: An Evaluation-Driven Framework](papers/04-customer-and-commerce/2606.08867-building-customer-support-ai-agents-at-100m-user-scale-an.md) | [2606.08867](https://arxiv.org/abs/2606.08867) | 04 Customer Support, Sales, and Commerce | Five production deployments plus large-scale A/B tests. AI transaction NPS +37 points and self-service rate +29 points (relative to the previous agent version), and validation of the correlation between offline evaluation and online outcomes |
| 2 | [Learning from Unreliable Operator References: Claim-Level Rewards for Customer Support Agents](papers/04-customer-and-commerce/2611.34341-learning-from-unreliable-operator-references-claim-level.md) | [2611.34341](https://arxiv.org/abs/2611.34341) | 04 Customer Support, Sales, and Commerce | Production randomized A/B test (8 days, approx. 17.5K conversations per group). Automation rate 63.3->80.8%, operator time per customer -30.4%, consultation errors 25.9->9.3% (expert review) |
| 3 | [Catching Developers in the Flow: Low-Latency Agentic Program Repair at Google Scale](papers/02-software-and-it-operations/2610.07289-catching-developers-in-the-flow-low-latency-agentic-program.md) | [2610.07289](https://arxiv.org/abs/2610.07289) | 02 Software Development and IT Operations | Deployed across Google. Proposed fixes for 295,508 changes, of which 28,554 were applied; accuracy 67.18% in manual evaluation of 195 cases. Telemetry plus developer interviews also yielded the operational finding that 'when a proposal is slow, developers start fixing it themselves' |
| 4 | [Self-evolving Agentic Customer Support System at LinkedIn](papers/04-customer-and-commerce/2608.10224-self-evolving-agentic-customer-support-system-at-linkedin.md) | [2608.10224](https://arxiv.org/abs/2608.10224) | 04 Customer Support, Sales, and Commerce | Two-week randomized A/B test on production traffic. Routing accuracy 38.2->68.8%, QA self-serve +9.0 points, cancellations +4.8 points. Self-evolving design built around staged rollout / rollback |
| 5 | [Screen Before You Serve: Simulation for Production Customer Experience AI Agents at 140M Scale](papers/04-customer-and-commerce/2609.30137-screen-before-you-serve-simulation-for-production-customer.md) | [2609.30137](https://arxiv.org/abs/2609.30137) | 04 Customer Support, Sales, and Commerce | In Nubank production (4 deployed versions), after confirming the correlation between simulator ranking and production ranking (Pearson r=0.74), ran a live A/B test (SSR +4.90 points, tNPS +36.69 points). The method itself -- 'measure by screening before releasing to production' -- is a contribution |
| 6 | [Learning Selective LLM Autonomy from Copilot Feedback in Enterprise Customer Support Workflows](papers/04-customer-and-commerce/2604.23855-learning-selective-llm-autonomy-from-copilot-feedback-in.md) | [2604.23855](https://arxiv.org/abs/2604.23855) | 04 Customer Support, Sales, and Commerce | Production online A/B test: average operator handling time 227->139 seconds (-39%), no drop in quality, and 45% fully automated. Offline tool accuracy 79.15% (strongest zero-shot comparison 47.78%) |
| 7 | [Traffic-R1: Reinforced LLMs Bring Human-Like Reasoning to Traffic Signal Control Systems](papers/06-energy-infrastructure-mobility/2508.02344-traffic-r1-reinforced-llms-bring-human-like-reasoning-to.md) | [2508.02344](https://arxiv.org/abs/2508.02344) | 06 Energy, Infrastructure, and Mobility | Actually deployed at 10 intersections in a Chinese city (affecting more than 55,000 people daily); a 6-week A/B test showed average queue 34.5->31.3 (-9.3%) and about 75% reduction in on-site work time. Simulation / out-of-distribution incident evaluations are also reported |
| 8 | [Progressive Crystallization: Turning Agent Exploration into Deterministic, Lower-Cost Workflows in Production](papers/02-software-and-it-operations/2607.07052-progressive-crystallization-turning-agent-exploration-into.md) | [2607.07052](https://arxiv.org/abs/2607.07052) | 02 Software Development and IT Operations | 8 months of operation of the Microsoft Azure Networking production platform. While incident volume roughly doubled, cost per case fell by more than 70%, more than 90% of general categories were resolved autonomously, average resolution time went from hours to minutes, and the false-positive repair rate was under 5%. The operational pattern of 'making explored procedures deterministic' is clear |
| 9 | [Banking Done Right: Redefining Retail Banking with Language-Centric AI](papers/08-finance-insurance-legal-public/2510.07645-banking-done-right-redefining-retail-banking-with-language.md) | [2510.07645](https://arxiv.org/abs/2510.07645) | 08 Finance, Insurance, Legal, and Public Sector | Production introduction at Ryt Bank, a regulator-approved AI-native bank in Malaysia. More than 50,000 users and about 80,000 transactions per month; hallucinations under 1.5% in production logs; two-factor authentication and human confirmation for fund transfers built in as regulatory requirements |
| 10 | [Autonomous Incident Resolution at Hyperscale: An Agentic AI Architecture for Network Operations](papers/06-energy-infrastructure-mobility/2606.09122-autonomous-incident-resolution-at-hyperscale-an-agentic-ai.md) | [2606.09122](https://arxiv.org/abs/2606.09122) | 06 Energy, Infrastructure, and Mobility | Deployed in a major cloud provider's production network operations. Reports autonomous resolution rate above 90% for understood failure modes, resolution time from hours to minutes (described as a two-digit improvement), incorrect repairs under 5%, and zero customer-visible impact. *Details on sample size and observation period are not confirmed, so the ranking is provisional |
| 11 | [LogSage: An LLM-Based Framework for CI/CD Failure Detection and Remediation with Industrial Validation](papers/02-software-and-it-operations/2506.03691-logsage-an-llm-based-framework-for-ci-cd-failure-detection.md) | [2506.03691](https://arxiv.org/abs/2506.03691) | 02 Software Development and IT Operations | One year of industrial deployment at ByteDance, processing more than 1.07 million runs with end-to-end accuracy above 80%. On a 367-case benchmark, accuracy above 98% and F1 +38 points |
| 12 | [Hybrid LLM-Deterministic Pipelines for Enterprise-Scale Code Migration at Bloomberg](papers/02-software-and-it-operations/2611.05457-hybrid-llm-deterministic-pipelines-for-enterprise-scale-code.md) | [2611.05457](https://arxiv.org/abs/2611.05457) | 02 Software Development and IT Operations | 729 migrations completed from 2,333 real campaign PRs at Bloomberg. Honestly analyzes from outcome data that the bottleneck was not generation but the owning teams' review, testing, and deployment costs (explicitly noted as an estimate of more than 1,000 person-days) |
| 13 | [IDP AutoOpt: Agent-Driven Optimization of Document Processing Pipeline Configurations](papers/03-enterprise-knowledge-work/2607.26075-idp-autoopt-agent-driven-optimization-of-document-processing.md) | [2607.26075](https://arxiv.org/abs/2607.26075) | 03 Enterprise Knowledge, Documents, and Business Support | Production deployment across multiple client projects (including cases on the scale of tens of millions of pages per month). On held-out tests, accuracy 88.0% at $0.022/page, outperforming human experts at 81.6% and $0.102/page, at 4.6x lower cost. Evaluation design that structurally prevents access to the test set |
| 14 | [IDP Accelerator: Agentic Document Intelligence from Extraction to Compliance Validation](papers/03-enterprise-knowledge-work/2602.23481-idp-accelerator-agentic-document-intelligence-from.md) | [2602.23481](https://arxiv.org/abs/2602.23481) | 03 Enterprise Knowledge, Documents, and Business Support | Reports deployment in healthcare, finance, legal, and other areas; in a healthcare provider's production system, accuracy 94->98%, operating cost -77%, and latency -80% (300 hours saved per month). *Caveat: some figures come from cited external case reports |
| 15 | [Lines and Ladders: A Context-Aware Multi-Agent Framework for Large-Scale Retail Price Taxonomy](papers/10-retail/2608.12674-lines-and-ladders-a-context-aware-multi-agent-framework-for.md) | [2608.12674](https://arxiv.org/abs/2608.12674) | 10 Retail | Walmart's production price governance (actual catalog of about 1 million items). Single-agent Lines F1 0.64->0.83 for the 3-agent version, and accuracy >90% in expert audit of 1,000 cases. The only registered paper in `10-retail`, with strong evidence |
| 16 | [Agent Security Meets Regulatory Reality -- A Practitioner Systematization of Autonomous-Agent Threats and Controls in Regulated Financial Systems](papers/08-finance-insurance-legal-public/2606.29142-agent-security-meets-regulatory-reality-a-practitioner.md) | [2606.29142](https://arxiv.org/abs/2606.29142) | 08 Finance, Insurance, Legal, and Public Sector | Production introduction for consumer credit KYC is the central evidence. About 4 out of 5 cases were resolved the same day via the automated route (before introduction, all cases took 2-3 days). Also reports negative results, such as over-verification due to the old policy RAG and about 1 in 9 legitimate applicants being unable to use the automated route because it assumes 2FA |
| 17 | [MADP: A Multi-Agent Pipeline for Sustainable Document Processing with Human-in-the-Loop](papers/03-enterprise-knowledge-work/2605.17159-madp-a-multi-agent-pipeline-for-sustainable-document.md) | [2605.17159](https://arxiv.org/abs/2605.17159) | 03 Enterprise Knowledge, Documents, and Business Support | 97.0% of 955 real documents in production deployment were completed automatically. Ablation on a stratified 100 cases isolated the contribution, from direct LLM 60.0% to the full configuration 98.5%. Explicitly states that the FTE and CO2 reduction rates (about 70%, etc.) are scenario estimates, not measurements |
| 18 | [UniDataAgent: An Ontology-Grounded Agent for Enterprise Question-to-Report Automation](papers/03-enterprise-knowledge-work/2609.27257-unidataagent-an-ontology-grounded-agent-for-enterprise.md) | [2609.27257](https://arxiv.org/abs/2609.27257) | 03 Enterprise Knowledge, Documents, and Business Support | Deployed at China Unicom. On 40 real enterprise questions, strict accuracy 95.0% (document RAG 72.5%), ontology construction from about one week to a few hours, and report generation from several business days to a few minutes. *The amount of cost savings is not confirmed |
| 19 | [Agentic AI in Industry: Adoption Level and Deployment Barriers](papers/01-foundations/2605.14675-agentic-ai-in-industry-adoption-level-and-deployment.md) | [2605.14675](https://arxiv.org/abs/2605.14675) | 01 Foundations and Adoption Frameworks | Field interview study of 16 people at 12 companies. Production integration remained at Level 1 (7 companies) to Level 3 (1 company), with zero at Level 4 and 5. Presents a diagnostic framing of the 'capability-deployment verification gap' (information asymmetry + lack of qualification review). Also honest in making no quantitative ROI claim |
| 20 | [Measuring Agents in Production](papers/09-deployment-evaluation-governance/2512.04123-measuring-agents-in-production.md) | [2512.04123](https://arxiv.org/abs/2512.04123) | 09 Deployment, Operations, Evaluation, and Governance | Empirical study based on 86 production/pilot-only surveys plus 20 case examples (14 in production). Quantifies field norms such as: 68% take at most 10 steps before human intervention, 47% fewer than 5 steps, and 75% rely not on formal benchmarks but on A/B tests, feedback, and production monitoring |
| 21 | [Efficient Benchmarking in Production: A Study of an Evolving LLM Agent](papers/09-deployment-evaluation-governance/2609.21267-efficient-benchmarking-in-production-a-study-of-an-evolving.md) | [2609.21267](https://arxiv.org/abs/2609.21267) | 09 Deployment, Operations, Evaluation, and Governance | For a production analytics agent with tens of thousands of monthly active users, a fixed difficulty-stratified subset of 200 questions (38.5% of a full run) achieved a pass-rate MAE of 1.03 points and was deployed into the production evaluation workflow. A practical method that 'makes the tradeoff between evaluation cost and fidelity configurable' |
| 22 | [Scaling Enterprise Agent Routing: Degradation, Diagnosis, and Recovery](papers/09-deployment-evaluation-governance/2606.17519-scaling-enterprise-agent-routing-degradation-cardiagnosis.md) | [2606.17519](https://arxiv.org/abs/2606.17519) | 09 Deployment, Operations, Evaluation, and Governance | Using an operational catalog of 110 agents and 584 tools and 1,435 production utterances, decomposes the routing F1 drop accompanying tool-count growth (16-23 points) into a search gap and a confusion gap. *Production deployment of the shortlisting intervention itself is not confirmed (offline validation) |
| 23 | [Configurable Clinical Information Extraction with Agentic RAG: What Works, What Breaks, and Why](papers/07-healthcare-and-life-sciences/2606.19602-configurable-clinical-information-extraction-with-agentic.md) | [2606.19602](https://arxiv.org/abs/2606.19602) | 07 Healthcare and Life Sciences | Deployed onto a hospital FHIR infrastructure; in a retrospective registry of 99 patients and 7,326 values, physician-verified acceptance rate was 96.5%, with 0 unsupported extractions (hallucinations). Also quantitatively shows that errors concentrate in date/time-type and table-type fields |
| 24 | [CLARITY: Clinical Assistant for Routing, Inference, and Triage](papers/07-healthcare-and-life-sciences/2510.02463-clarity-clinical-assistant-for-routing-inference-and-triage.md) | [2510.02463](https://arxiv.org/abs/2510.02463) | 07 Healthcare and Life Sciences | Pilot integrated into a nationwide telehealth platform, with 55,856 conversations. Triage accuracy P@1 77% and R@3 96%; urgent determinations were 7.4% of conversations. Design combining offline evaluation (physician annotation) with the pilot |
| 25 | [From Benchmark to Bench: Can Agents Survive Real-World Drug Discovery?](papers/07-healthcare-and-life-sciences/2610.06411-from-benchmark-to-bench-can-agents-survive-real-world-drug.md) | [2610.06411](https://arxiv.org/abs/2610.06411) | 07 Healthcare and Life Sciences | Retrospectively re-ran 9 real drug-discovery campaigns from GSK, Sanofi, and AstraZeneca, and blinded-evaluation chemists could not distinguish agent proposals from holdout compounds. Identified the bottleneck as predictive model accuracy, not generation |
| 26 | [Agentic AI for Commercial Insurance Underwriting with Adversarial Self-Critique](papers/08-finance-insurance-legal-public/2602.13213-agentic-ai-for-commercial-insurance-underwriting-with.md) | [2602.13213](https://arxiv.org/abs/2602.13213) | 08 Finance, Insurance, Legal, and Public Sector | In a like-for-like comparison on 500 expert-adjudicated cases, the version with a critic agent achieved accuracy 92->96% (McNemar test p=0.003), hallucination rate 11.3->3.8%, and median processing time 120->20 minutes. *Offline evaluation only; production introduction is not confirmed |
| 27 | [STRIDE: A Systematic Framework for Selecting AI Modalities -- Agentic AI, AI Assistants, or LLM Calls](papers/01-foundations/2512.02228-stride-a-systematic-framework-for-selecting-ai-modalities.md) | [2512.02228](https://arxiv.org/abs/2512.02228) | 01 Foundations and Adoption Frameworks | A selection framework addressing 'when not to use an agent'. On 30 real-world tasks, accuracy 92.0% and a 45.3% reduction in excessive agent adoption; also reports expert (SRE and legal) participation in calibration. *Production operation in a specific organization is not confirmed |
| 28 | [Building AI That Works: ESnet's Pragmatic Approach to AI-Driven Operational Excellence](papers/06-energy-infrastructure-mobility/2607.22948-building-ai-that-works-esnet-s-pragmatic-approach-to-ai.md) | [2607.22948](https://arxiv.org/abs/2607.22948) | 06 Energy, Infrastructure, and Mobility | A 6-month pilot test introduction into the ESnet NOC's ServiceNow production environment. 6 of 7 NOC operators voluntarily adopted chat, and version-managed 'skills' reduced task steps from 10 to 4. *Explicitly notes that systematic evaluation of operational efficiency, such as resolution time, remains future work |
| 29 | [CausalPulse: An Industrial-Grade Neurosymbolic Multi-Agent Copilot for Causal Diagnostics in Smart Manufacturing](papers/05-manufacturing-supply-chain-logistics/2603.29755-causalpulse-an-industrial-grade-neurosymbolic-multi-agent.md) | [2603.29755](https://arxiv.org/abs/2603.29755) | 05 Manufacturing, Supply Chain, and Logistics | Being deployed at Robert Bosch manufacturing plants (ingesting on-site data via OPC UA). Characterized by honest reporting that separates the high workflow success rate (98.0-98.73%) from the low root-cause identification accuracy (precision 0.46 / recall 0.40) |
| 30 | [Agentic AI Orchestration Framework for Spatial Intelligence: Supply Chain Deployment](papers/05-manufacturing-supply-chain-logistics/2610.34569-agentic-ai-orchestration-framework-for-spatial-intelligence.md) | [2610.34569](https://arxiv.org/abs/2610.34569) | 05 Manufacturing, Supply Chain, and Logistics | A 3-month, 3-iteration PoC in an operating supply-chain deployment. Unsupported claims -25%, workflow time -50%, and decision latency -60% (including blocking approvals). *The authors note this is deployment observation, not a controlled experiment, and absolute values are not disclosed |

### Domain breakdown

| Domain | Count | Ranks |
|---|---:|---|
| 01 Foundations and Adoption Frameworks | 2 | 19, 27 |
| 02 Software Development and IT Operations | 4 | 3, 8, 11, 12 |
| 03 Enterprise Knowledge, Documents, and Business Support | 4 | 13, 14, 17, 18 |
| 04 Customer Support, Sales, and Commerce | 5 | 1, 2, 4, 5, 6 |
| 05 Manufacturing, Supply Chain, and Logistics | 2 | 29, 30 |
| 06 Energy, Infrastructure, and Mobility | 3 | 7, 10, 28 |
| 07 Healthcare and Life Sciences | 3 | 23, 24, 25 |
| 08 Finance, Insurance, Legal, and Public Sector | 3 | 9, 16, 26 |
| 09 Deployment, Operations, Evaluation, and Governance | 3 | 20, 21, 22 |
| 10 Retail | 1 | 15 |
| **Total** | **30** | |

### How to read by theme

- **Production cases that proved effectiveness with A/B tests**: ranks 1, 2, 4, 5, 6, 7
- **Cases proved with production telemetry and volume of results**: ranks 3, 8, 9, 10, 11, 12, 15, 16
- **Practical adoption and operations findings (measurement and governance)**: ranks 8, 19, 20, 21, 22, 28
- **Cases rigorously validated with real data and expert evaluation before production introduction**: ranks 23, 25, 26, 27, 29

### Runners-up (just outside the selection)

These papers missed the 30 due to domain caps or differences in the type of evidence, but are well worth reading.

- [BitsAI-Fix](papers/02-software-and-it-operations/2508.03487-bitsai-fix-llm-driven-approach-for-automated-lint-error.md) ([2508.03487](https://arxiv.org/abs/2508.03487)) -- In ByteDance production, supporting more than 5,000 engineers, resolving more than 12,000 issues, and repair accuracy of about 85%. Runner-up because it is limited to the lint area and the form of human oversight is not confirmed
- [PowerChain](papers/06-energy-infrastructure-mobility/2508.17094-powerchain-a-verifiable-agentic-ai-system-for-automating.md) ([2508.17094](https://arxiv.org/abs/2508.17094)) -- Holdout evaluation on 30 unseen tasks using real feeder data from an actual utility (VEC). Runner-up because production introduction is not confirmed
- [EHR-MCP](papers/07-healthcare-and-life-sciences/2509.15957-ehr-mcp-real-world-evaluation-of-clinical-information.md) ([2509.15957](https://arxiv.org/abs/2509.15957)) -- Real-environment evaluation within an operating system at Keio University Hospital. Runner-up because the number of cases is small, at only 8 cases
- [IBM CUGA (From Benchmarks to Business Impact)](papers/09-deployment-evaluation-governance/2510.23856-from-benchmarks-to-business-impact-deploying-ibm-generalist.md) ([2510.23856](https://arxiv.org/abs/2510.23856)) -- IBM BPO talent-acquisition pilot. Runner-up because the business effects (time from about 20 minutes to 2-5 minutes, etc.) are explicitly stated to be preliminary estimates
- [Flowr](papers/05-manufacturing-supply-chain-logistics/2604.05987-flowr-scaling-up-retail-supply-chain-operations-through.md) ([2604.05987](https://arxiv.org/abs/2604.05987)) -- PoC with a large supermarket chain, expert evaluation 4.7/5 and 16% improvement in route optimization. Runner-up because migration to production is not confirmed
- [FinRobot](papers/08-finance-insurance-legal-public/2506.01423-finrobot-generative-business-process-ai-agents-for.md) ([2506.01423](https://arxiv.org/abs/2506.01423)) -- Reports reconstructing workflows from historical records with processing time -40% and error rate -94%, but runner-up because this is not a record of continuous production operation

* Limitations of each paper (sample size, single-organization cases, the distinction between estimates and measurements, etc.) are described in Section 8 of each linked detail file. Caveats for ranks 10, 14, 22, 26, and 27 in particular are also noted in the list above.

## Paper List

<!-- PAPER-LIST:START -->
Total registered papers: **77**

### 01. Foundations and Adoption Frameworks (`01-foundations`, 7 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | A Practical Guide to Agentic AI Transition in Organizations | Eranga Bandara et al. | [2602.10122](https://arxiv.org/abs/2602.10122) | [Details](papers/01-foundations/2602.10122-a-practical-guide-to-agentic-ai-transition-in-organizations.md) |
| 2026 | A Reference Architecture for Integrating Agentic AI into Enterprise Software: Responsibilities, Interactions, and Variability | Mingqin Yu et al. | [2610.14818](https://arxiv.org/abs/2610.14818) | [Details](papers/01-foundations/2610.14818-a-reference-architecture-for-integrating-agentic-ai-into.md) |
| 2026 | Agentic AI in Industry: Adoption Level and Deployment Barriers | Spyridon Alvanakis Apostolou et al. | [2605.14675](https://arxiv.org/abs/2605.14675) | [Details](papers/01-foundations/2605.14675-agentic-ai-in-industry-adoption-level-and-deployment.md) |
| 2026 | Making Sense of AI Agents Hype: Adoption, Architectures, and Takeaways from Practitioners | Ruoyu Su et al. | [2604.00189](https://arxiv.org/abs/2604.00189) | [Details](papers/01-foundations/2604.00189-making-sense-of-ai-agents-hype-adoption-architectures-and.md) |
| 2025 | Empowering Real-World: A Survey on the Technology, Practice, and Evaluation of LLM-driven Industry Agents | Yihong Tang et al. | [2510.17491](https://arxiv.org/abs/2510.17491) | [Details](papers/01-foundations/2510.17491-empowering-real-world-a-survey-on-the-technology-practice.md) |
| 2025 | STRIDE: A Systematic Framework for Selecting AI Modalities -- Agentic AI, AI Assistants, or LLM Calls | Shubhi Asthana et al. | [2512.02228](https://arxiv.org/abs/2512.02228) | [Details](papers/01-foundations/2512.02228-stride-a-systematic-framework-for-selecting-ai-modalities.md) |
| 2025 | Will Agents Replace Us? Perceptions of Autonomous Multi-Agent AI | Nikola Balic | [2506.02055](https://arxiv.org/abs/2506.02055) | [Details](papers/01-foundations/2506.02055-will-agents-replace-us-perceptions-of-autonomous-multi-agent.md) |

### 02. Software Development and IT Operations (`02-software-and-it-operations`, 10 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | Building an Internal Coding Agent at Zup: Lessons and Open Questions | Gustavo Pinto et al. | [2604.09805](https://arxiv.org/abs/2604.09805) | [Details](papers/02-software-and-it-operations/2604.09805-building-an-internal-coding-agent-at-zup-lessons-and-open.md) |
| 2026 | Catching Developers in the Flow: Low-Latency Agentic Program Repair at Google Scale | Celal Ziftci et al. | [2610.07289](https://arxiv.org/abs/2610.07289) | [Details](papers/02-software-and-it-operations/2610.07289-catching-developers-in-the-flow-low-latency-agentic-program.md) |
| 2026 | Compose: Orchestrating Coding Agents for Large-Scale Multi-Repository Code Migrations | Pantazis Deligiannis et al. | [2612.06202](https://arxiv.org/abs/2612.06202) | [Details](papers/02-software-and-it-operations/2612.06202-compose-orchestrating-coding-agents-for-large-scale-multi.md) |
| 2026 | Hybrid LLM-Deterministic Pipelines for Enterprise-Scale Code Migration at Bloomberg | Mario Corchero et al. | [2611.05457](https://arxiv.org/abs/2611.05457) | [Details](papers/02-software-and-it-operations/2611.05457-hybrid-llm-deterministic-pipelines-for-enterprise-scale-code.md) |
| 2026 | Pomona: Continuous Code Quality Improvement via Small, Agentic Pull Requests at Bloomberg | David Williams et al. | [2606.06752](https://arxiv.org/abs/2606.06752) | [Details](papers/02-software-and-it-operations/2606.06752-pomona-continuous-code-quality-improvement-via-small-agentic.md) |
| 2026 | Progressive Crystallization: Turning Agent Exploration into Deterministic, Lower-Cost Workflows in Production | Arun Malik | [2607.07052](https://arxiv.org/abs/2607.07052) | [Details](papers/02-software-and-it-operations/2607.07052-progressive-crystallization-turning-agent-exploration-into.md) |
| 2026 | Rebuilding an Enterprise Software Development Lifecycle Around Coding Agents: An Industrial Experience Report from the London Specialty Insurance Market | Remo H. Jansen et al. | [2612.15607](https://arxiv.org/abs/2612.15607) | [Details](papers/02-software-and-it-operations/2612.15607-rebuilding-an-enterprise-software-development-lifecycle.md) |
| 2026 | Shared Organizational Memory for Enterprise Coding Agents: System Design and Deployment Snapshot | Harsh Rao Dhanyamraju et al. | [2608.00122](https://arxiv.org/abs/2608.00122) | [Details](papers/02-software-and-it-operations/2608.00122-shared-organizational-memory-for-enterprise-coding-agents.md) |
| 2025 | BitsAI-Fix: LLM-Driven Approach for Automated Lint Error Resolution in Practice | Yuanpeng Li et al. | [2508.03487](https://arxiv.org/abs/2508.03487) | [Details](papers/02-software-and-it-operations/2508.03487-bitsai-fix-llm-driven-approach-for-automated-lint-error.md) |
| 2025 | LogSage: An LLM-Based Framework for CI/CD Failure Detection and Remediation with Industrial Validation | Weiyuan Xu et al. | [2506.03691](https://arxiv.org/abs/2506.03691) | [Details](papers/02-software-and-it-operations/2506.03691-logsage-an-llm-based-framework-for-ci-cd-failure-detection.md) |

### 03. Enterprise Knowledge, Documents, and Business Support (`03-enterprise-knowledge-work`, 7 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | GUIDE: Governed Unified Intelligence for Document-to-Artifact Generation in Enterprise Settings | Shivali Dalmia et al. | [2608.12133](https://arxiv.org/abs/2608.12133) | [Details](papers/03-enterprise-knowledge-work/2608.12133-guide-governed-unified-intelligence-for-document-to-artifact.md) |
| 2026 | IDP Accelerator: Agentic Document Intelligence from Extraction to Compliance Validation | Md Mofijul Islam et al. | [2602.23481](https://arxiv.org/abs/2602.23481) | [Details](papers/03-enterprise-knowledge-work/2602.23481-idp-accelerator-agentic-document-intelligence-from.md) |
| 2026 | IDP AutoOpt: Agent-Driven Optimization of Document Processing Pipeline Configurations | David Kaleko et al. | [2607.26075](https://arxiv.org/abs/2607.26075) | [Details](papers/03-enterprise-knowledge-work/2607.26075-idp-autoopt-agent-driven-optimization-of-document-processing.md) |
| 2026 | MADP: A Multi-Agent Pipeline for Sustainable Document Processing with Human-in-the-Loop | Diego Gosmar et al. | [2605.17159](https://arxiv.org/abs/2605.17159) | [Details](papers/03-enterprise-knowledge-work/2605.17159-madp-a-multi-agent-pipeline-for-sustainable-document.md) |
| 2026 | UniDataAgent: An Ontology-Grounded Agent for Enterprise Question-to-Report Automation | Yutai Duan et al. | [2609.27257](https://arxiv.org/abs/2609.27257) | [Details](papers/03-enterprise-knowledge-work/2609.27257-unidataagent-an-ontology-grounded-agent-for-enterprise.md) |
| 2025 | E2E Process Automation Leveraging Generative AI and IDP-Based Automation Agent: A Case Study on Corporate Expense Processing | Cheonsu Jeong et al. | [2505.20733](https://arxiv.org/abs/2505.20733) | [Details](papers/03-enterprise-knowledge-work/2505.20733-e2e-process-automation-leveraging-generative-ai-and-idp.md) |
| 2024 | Automating the Enterprise with Foundation Models | Michael Wornow et al. | [2405.03710](https://arxiv.org/abs/2405.03710) | [Details](papers/03-enterprise-knowledge-work/2405.03710-automating-the-enterprise-with-foundation-models.md) |

### 04. Customer Support, Sales, and Commerce (`04-customer-and-commerce`, 10 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | Bridging Search and CRM: Productionizing AI Product Research Agents for Customer Re-Engagement | Mandar Kulkarni et al. | [2608.18543](https://arxiv.org/abs/2608.18543) | [Details](papers/04-customer-and-commerce/2608.18543-bridging-search-and-crm-productionizing-ai-product-research.md) |
| 2026 | Building Customer Support AI Agents at 100M-User Scale: An Evaluation-Driven Framework | Aman Gupta et al. | [2606.08867](https://arxiv.org/abs/2606.08867) | [Details](papers/04-customer-and-commerce/2606.08867-building-customer-support-ai-agents-at-100m-user-scale-an.md) |
| 2026 | Learning Selective LLM Autonomy from Copilot Feedback in Enterprise Customer Support Workflows | Nikita Borovkov et al. | [2604.23855](https://arxiv.org/abs/2604.23855) | [Details](papers/04-customer-and-commerce/2604.23855-learning-selective-llm-autonomy-from-copilot-feedback-in.md) |
| 2026 | Learning from Unreliable Operator References: Claim-Level Rewards for Customer Support Agents | Dmitrii Stoianov et al. | [2611.34341](https://arxiv.org/abs/2611.34341) | [Details](papers/04-customer-and-commerce/2611.34341-learning-from-unreliable-operator-references-claim-level.md) |
| 2026 | Screen Before You Serve: Simulation for Production Customer Experience AI Agents at 140M Scale | Edesio Alcobaça et al. | [2609.30137](https://arxiv.org/abs/2609.30137) | [Details](papers/04-customer-and-commerce/2609.30137-screen-before-you-serve-simulation-for-production-customer.md) |
| 2026 | Self-evolving Agentic Customer Support System at LinkedIn | Chih Hui Wang et al. | [2608.10224](https://arxiv.org/abs/2608.10224) | [Details](papers/04-customer-and-commerce/2608.10224-self-evolving-agentic-customer-support-system-at-linkedin.md) |
| 2025 | CRMAgent: A Multi-Agent LLM System for E-Commerce CRM Message Template Generation | Yinzhu Quan et al. | [2507.08325](https://arxiv.org/abs/2507.08325) | [Details](papers/04-customer-and-commerce/2507.08325-crmagent-a-multi-agent-llm-system-for-e-commerce-crm-message.md) |
| 2025 | Cloning a Conversational Voice AI Agent from Call Recording Datasets for Telesales | Krittanon Kaewtawee et al. | [2509.04871](https://arxiv.org/abs/2509.04871) | [Details](papers/04-customer-and-commerce/2509.04871-cloning-a-conversational-voice-ai-agent-from-call-recording.md) |
| 2025 | MindFlow: Revolutionizing E-commerce Customer Support with Multimodal LLM Agents | Ming Gong et al. | [2507.05330](https://arxiv.org/abs/2507.05330) | [Details](papers/04-customer-and-commerce/2507.05330-mindflow-revolutionizing-e-commerce-customer-support-with.md) |
| 2025 | NEMO-4-PAYPAL: Leveraging NVIDIA's Nemo Framework for empowering PayPal's Commerce Agent | Sudhanshu Garg et al. | [2512.21578](https://arxiv.org/abs/2512.21578) | [Details](papers/04-customer-and-commerce/2512.21578-nemo-4-paypal-leveraging-nvidia-s-nemo-framework-for.md) |

### 05. Manufacturing, Supply Chain, and Logistics (`05-manufacturing-supply-chain-logistics`, 9 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | AI Agentic Selective Laser Sintering Process Optimization | Peter Pak et al. | [2608.25928](https://arxiv.org/abs/2608.25928) | [Details](papers/05-manufacturing-supply-chain-logistics/2608.25928-ai-agentic-selective-laser-sintering-process-optimization.md) |
| 2026 | Agentic AI Orchestration Framework for Spatial Intelligence: Supply Chain Deployment | Constantinos Papantoniou et al. | [2610.34569](https://arxiv.org/abs/2610.34569) | [Details](papers/05-manufacturing-supply-chain-logistics/2610.34569-agentic-ai-orchestration-framework-for-spatial-intelligence.md) |
| 2026 | Agentic AI-enabled Semantic Commissioning of a Cognitive Digital Twin for Reconfigurable Manufacturing | Yangyang Liu et al. | [2609.09503](https://arxiv.org/abs/2609.09503) | [Details](papers/05-manufacturing-supply-chain-logistics/2609.09503-agentic-ai-enabled-semantic-commissioning-of-a-cognitive.md) |
| 2026 | CausalPulse: An Industrial-Grade Neurosymbolic Multi-Agent Copilot for Causal Diagnostics in Smart Manufacturing | Chathurangi Shyalika et al. | [2603.29755](https://arxiv.org/abs/2603.29755) | [Details](papers/05-manufacturing-supply-chain-logistics/2603.29755-causalpulse-an-industrial-grade-neurosymbolic-multi-agent.md) |
| 2026 | Flowr -- Scaling Up Retail Supply Chain Operations Through Agentic AI in Large Scale Supermarket Chains | Eranga Bandara et al. | [2604.05987](https://arxiv.org/abs/2604.05987) | [Details](papers/05-manufacturing-supply-chain-logistics/2604.05987-flowr-scaling-up-retail-supply-chain-operations-through.md) |
| 2025 | Human-AI Co-Embodied Intelligence for Scientific Experimentation and Manufacturing | Xinyi Lin et al. | [2511.02071](https://arxiv.org/abs/2511.02071) | [Details](papers/05-manufacturing-supply-chain-logistics/2511.02071-human-ai-co-embodied-intelligence-for-scientific.md) |
| 2025 | Hybrid Agentic AI and Multi-Agent Systems in Smart Manufacturing | Mojtaba A. Farahani et al. | [2511.18258](https://arxiv.org/abs/2511.18258) | [Details](papers/05-manufacturing-supply-chain-logistics/2511.18258-hybrid-agentic-ai-and-multi-agent-systems-in-smart.md) |
| 2025 | IM-Chat: A Multi-agent LLM Framework Integrating Tool-Calling and Diffusion Modeling for Knowledge Transfer in Injection Molding Industry | Junhyeong Lee et al. | [2507.15268](https://arxiv.org/abs/2507.15268) | [Details](papers/05-manufacturing-supply-chain-logistics/2507.15268-im-chat-a-multi-agent-llm-framework-integrating-tool-calling.md) |
| 2024 | A Large Language Model-based multi-agent manufacturing system for intelligent shopfloor | Zhen Zhao et al. | [2405.16887](https://arxiv.org/abs/2405.16887) | [Details](papers/05-manufacturing-supply-chain-logistics/2405.16887-a-large-language-model-based-multi-agent-manufacturing.md) |

### 06. Energy, Infrastructure, and Mobility (`06-energy-infrastructure-mobility`, 9 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | Aether: Network Validation Using Agentic AI and Digital Twin | Jordan Auge et al. | [2604.18233](https://arxiv.org/abs/2604.18233) | [Details](papers/06-energy-infrastructure-mobility/2604.18233-aether-network-validation-using-agentic-ai-and-digital-twin.md) |
| 2026 | Autonomous Incident Resolution at Hyperscale: An Agentic AI Architecture for Network Operations | Arun Malik | [2606.09122](https://arxiv.org/abs/2606.09122) | [Details](papers/06-energy-infrastructure-mobility/2606.09122-autonomous-incident-resolution-at-hyperscale-an-agentic-ai.md) |
| 2026 | Building AI That Works: ESnet's Pragmatic Approach to AI-Driven Operational Excellence | Bin Dong et al. | [2607.22948](https://arxiv.org/abs/2607.22948) | [Details](papers/06-energy-infrastructure-mobility/2607.22948-building-ai-that-works-esnet-s-pragmatic-approach-to-ai.md) |
| 2026 | Closed-Loop LLM Co-Pilots for Digital Agriculture | Serge Kernbach | [2608.09949](https://arxiv.org/abs/2608.09949) | [Details](papers/06-energy-infrastructure-mobility/2608.09949-closed-loop-llm-co-pilots-for-digital-agriculture.md) |
| 2026 | Coordinated Control of Multiple Construction Machines Using LLM-Generated Behavior Trees with Flag-Based Synchronization | Akinosuke Tsutsumi et al. | [2602.01041](https://arxiv.org/abs/2602.01041) | [Details](papers/06-energy-infrastructure-mobility/2602.01041-coordinated-control-of-multiple-construction-machines-using.md) |
| 2026 | Deploying and Evaluating a Smart-Agriculture Agentic Engine for Full-Season Soybean Farm Operations | Ao Qu et al. | [2609.00106](https://arxiv.org/abs/2609.00106) | [Details](papers/06-energy-infrastructure-mobility/2609.00106-deploying-and-evaluating-a-smart-agriculture-agentic-engine.md) |
| 2026 | Narrow and Deep: An Ontology Tower as the Knowledge of an LLM Agent for an Industrial Equipment System | Younghwan Joo et al. | [2610.11768](https://arxiv.org/abs/2610.11768) | [Details](papers/06-energy-infrastructure-mobility/2610.11768-narrow-and-deep-an-ontology-tower-as-the-knowledge-of-an-llm.md) |
| 2025 | PowerChain: A Verifiable Agentic AI System for Automating Distribution Grid Analyses | Emmanuel O. Badmus et al. | [2508.17094](https://arxiv.org/abs/2508.17094) | [Details](papers/06-energy-infrastructure-mobility/2508.17094-powerchain-a-verifiable-agentic-ai-system-for-automating.md) |
| 2025 | Traffic-R1: Reinforced LLMs Bring Human-Like Reasoning to Traffic Signal Control Systems | Xingchen Zou et al. | [2508.02344](https://arxiv.org/abs/2508.02344) | [Details](papers/06-energy-infrastructure-mobility/2508.02344-traffic-r1-reinforced-llms-bring-human-like-reasoning-to.md) |

### 07. Healthcare and Life Sciences (`07-healthcare-and-life-sciences`, 9 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | Configurable Clinical Information Extraction with Agentic RAG: What Works, What Breaks, and Why | Osman Alperen Çinar-Koraş et al. | [2606.19602](https://arxiv.org/abs/2606.19602) | [Details](papers/07-healthcare-and-life-sciences/2606.19602-configurable-clinical-information-extraction-with-agentic.md) |
| 2026 | DR. INFO at the Point of Care: A Prospective Pilot Study of Physician-Perceived Value of an Agentic AI Clinical Assistant | Rogerio Corga Da Silva et al. | [2604.16346](https://arxiv.org/abs/2604.16346) | [Details](papers/07-healthcare-and-life-sciences/2604.16346-dr-info-at-the-point-of-care-a-prospective-pilot-study-of.md) |
| 2026 | Designing a Robust LLM-Based Evaluation System for Agentic AI in Drug Discovery Through Human Alignment | Emma Granqvist et al. | [2608.21057](https://arxiv.org/abs/2608.21057) | [Details](papers/07-healthcare-and-life-sciences/2608.21057-designing-a-robust-llm-based-evaluation-system-for-agentic.md) |
| 2026 | From Benchmark to Bench: Can Agents Survive Real-World Drug Discovery? | Pierre Llompart et al. | [2610.06411](https://arxiv.org/abs/2610.06411) | [Details](papers/07-healthcare-and-life-sciences/2610.06411-from-benchmark-to-bench-can-agents-survive-real-world-drug.md) |
| 2026 | VirtualTrialHarness: Coordinating Agentic Operationalization of Virtual Trial Protocols Across Complex Clinical Schemas | Pengze Li et al. | [2611.05551](https://arxiv.org/abs/2611.05551) | [Details](papers/07-healthcare-and-life-sciences/2611.05551-virtualtrialharness-coordinating-agentic-operationalization.md) |
| 2025 | A Field Guide to Deploying AI Agents in Clinical Practice | Jack Gallifant et al. | [2509.26153](https://arxiv.org/abs/2509.26153) | [Details](papers/07-healthcare-and-life-sciences/2509.26153-a-field-guide-to-deploying-ai-agents-in-clinical-practice.md) |
| 2025 | CLARITY: Clinical Assistant for Routing, Inference, and Triage | Vladimir Shaposhnikov et al. | [2510.02463](https://arxiv.org/abs/2510.02463) | [Details](papers/07-healthcare-and-life-sciences/2510.02463-clarity-clinical-assistant-for-routing-inference-and-triage.md) |
| 2025 | DiscoVerse: Multi-Agent Pharmaceutical Co-Scientist for Traceable Drug Discovery and Reverse Translation | Xiaochen Zheng et al. | [2511.18259](https://arxiv.org/abs/2511.18259) | [Details](papers/07-healthcare-and-life-sciences/2511.18259-discoverse-multi-agent-pharmaceutical-co-scientist-for.md) |
| 2025 | EHR-MCP: Real-world Evaluation of Clinical Information Retrieval by Large Language Models via Model Context Protocol | Kanato Masayoshi et al. | [2509.15957](https://arxiv.org/abs/2509.15957) | [Details](papers/07-healthcare-and-life-sciences/2509.15957-ehr-mcp-real-world-evaluation-of-clinical-information.md) |

### 08. Finance, Insurance, Legal, and Public Sector (`08-finance-insurance-legal-public`, 9 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | Agent Security Meets Regulatory Reality -- A Practitioner Systematization of Autonomous-Agent Threats and Controls in Regulated Financial Systems | Krishna Mohan Guda Nagavenkata Srinivasa et al. | [2606.29142](https://arxiv.org/abs/2606.29142) | [Details](papers/08-finance-insurance-legal-public/2606.29142-agent-security-meets-regulatory-reality-a-practitioner.md) |
| 2026 | Agentic AI for Commercial Insurance Underwriting with Adversarial Self-Critique | Joyjit Roy et al. | [2602.13213](https://arxiv.org/abs/2602.13213) | [Details](papers/08-finance-insurance-legal-public/2602.13213-agentic-ai-for-commercial-insurance-underwriting-with.md) |
| 2025 | Agentic AI for Financial Crime Compliance | Henrik Axelsen et al. | [2509.13137](https://arxiv.org/abs/2509.13137) | [Details](papers/08-finance-insurance-legal-public/2509.13137-agentic-ai-for-financial-crime-compliance.md) |
| 2025 | AuditAgent: Expert-Guided Multi-Agent Reasoning for Cross-Document Fraudulent Evidence Discovery | Songran Bai et al. | [2510.00156](https://arxiv.org/abs/2510.00156) | [Details](papers/08-finance-insurance-legal-public/2510.00156-auditagent-expert-guided-multi-agent-reasoning-for-cross.md) |
| 2025 | Banking Done Right: Redefining Retail Banking with Language-Centric AI | Xin Jie Chua et al. | [2510.07645](https://arxiv.org/abs/2510.07645) | [Details](papers/08-finance-insurance-legal-public/2510.07645-banking-done-right-redefining-retail-banking-with-language.md) |
| 2025 | Compliance Brain Assistant: Conversational Agentic AI for Assisting Compliance Tasks in Enterprise Environments | Shitong Zhu et al. | [2507.17289](https://arxiv.org/abs/2507.17289) | [Details](papers/08-finance-insurance-legal-public/2507.17289-compliance-brain-assistant-conversational-agentic-ai-for.md) |
| 2025 | FinRobot: Generative Business Process AI Agents for Enterprise Resource Planning in Finance | Hongyang Yang et al. | [2506.01423](https://arxiv.org/abs/2506.01423) | [Details](papers/08-finance-insurance-legal-public/2506.01423-finrobot-generative-business-process-ai-agents-for.md) |
| 2025 | Structuring the Unstructured: A Multi-Agent System for Extracting and Querying Financial KPIs and Guidance | Chanyeol Choi et al. | [2505.19197](https://arxiv.org/abs/2505.19197) | [Details](papers/08-finance-insurance-legal-public/2505.19197-structuring-the-unstructured-a-multi-agent-system-for.md) |
| 2024 | LAW: Legal Agentic Workflows for Custody and Fund Services Contracts | William Watson et al. | [2412.11063](https://arxiv.org/abs/2412.11063) | [Details](papers/08-finance-insurance-legal-public/2412.11063-law-legal-agentic-workflows-for-custody-and-fund-services.md) |

### 09. Deployment, Operations, Evaluation, and Governance (`09-deployment-evaluation-governance`, 6 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | Efficient Benchmarking in Production: A Study of an Evolving LLM Agent | Yining She et al. | [2609.21267](https://arxiv.org/abs/2609.21267) | [Details](papers/09-deployment-evaluation-governance/2609.21267-efficient-benchmarking-in-production-a-study-of-an-evolving.md) |
| 2026 | Governance by Design: Architecting Agentic AI for Organizational Learning and Scalable Autonomy | Nelly Dux et al. | [2605.20210](https://arxiv.org/abs/2605.20210) | [Details](papers/09-deployment-evaluation-governance/2605.20210-governance-by-design-architecting-agentic-ai-for.md) |
| 2026 | Scaling Enterprise Agent Routing: Degradation, Diagnosis, and Recovery | Kellen Gillespie et al. | [2606.17519](https://arxiv.org/abs/2606.17519) | [Details](papers/09-deployment-evaluation-governance/2606.17519-scaling-enterprise-agent-routing-degradation-cardiagnosis.md) |
| 2025 | Continuous Benchmark Generation for Evaluating Enterprise-scale LLM Agents | Divyanshu Saxena et al. | [2511.10049](https://arxiv.org/abs/2511.10049) | [Details](papers/09-deployment-evaluation-governance/2511.10049-continuous-benchmark-generation-for-evaluating-enterprise.md) |
| 2025 | From Benchmarks to Business Impact: Deploying IBM Generalist Agent in Enterprise Production | Segev Shlomov et al. | [2510.23856](https://arxiv.org/abs/2510.23856) | [Details](papers/09-deployment-evaluation-governance/2510.23856-from-benchmarks-to-business-impact-deploying-ibm-generalist.md) |
| 2025 | Measuring Agents in Production | Melissa Z. Pan et al. | [2512.04123](https://arxiv.org/abs/2512.04123) | [Details](papers/09-deployment-evaluation-governance/2512.04123-measuring-agents-in-production.md) |

### 10. Retail (`10-retail`, 1 papers)

| Year | Title | Author | arXiv ID | Details |
|---|---|---|---|---|
| 2026 | Lines and Ladders: A Context-Aware Multi-Agent Framework for Large-Scale Retail Price Taxonomy | Ravi Teja Chunduri et al. | [2608.12674](https://arxiv.org/abs/2608.12674) | [Details](papers/10-retail/2608.12674-lines-and-ladders-a-context-aware-multi-agent-framework-for.md) |
<!-- PAPER-LIST:END -->

## Management and updates

To add a paper, create `papers/<domain>/<arxiv-id>-<english-slug>.md` based on [templates/paper.md](templates/paper.md), then use the following scripts to update and validate `papers/index.yaml` and the paper list in this README.

```bash
python3 scripts/build_index.py
python3 scripts/validate.py
```
