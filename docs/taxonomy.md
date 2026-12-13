# Domain definitions (taxonomy)

Each paper has exactly one primary domain, and is placed in `papers/<domain>/`.
The primary domain is determined by "which industry's work / field problem the paper's main contribution targets".
What is made to run autonomously (tool use, multi-agent, etc.) and the research method are cross-cutting themes, expressed in `tags`.

## Rules for deciding the primary domain

1. If a specific business / industry domain is the main target, choose the corresponding domain among `02` to `08` and `10` (except when cross-domain adoption findings are the main contribution).
2. If it spans multiple domains, choose based on where the center of the cases, evaluation, and data lies.
3. If the main contribution is a cross-domain survey, adoption framework, maturity, or cost-effectiveness review, use `01-foundations`.
4. If the main contribution is cross-domain practical knowledge on deployment, operations, evaluation, and governance, use `09-deployment-evaluation-governance`.
   If it was verified in a specific domain's field, prioritize that domain (`02` to `08`, `10`), and
   express the deployment/operations perspective in `tags`.
5. If the main target is a retailer's business operations (products, stores, EC store operations), choose `10-retail`.
   Even for a retail paper, if customer support / sales support is the main target, use `04-customer-and-commerce` and set `industry` to `retail`.

| dir | Domain | Industrial problems covered | Out-of-scope boundary examples |
|---|---|---|---|
| `01-foundations` | Foundations and Adoption Frameworks | Surveys of industrial applications, frameworks for adoption maturity and ROI, reference architectures for enterprises, analysis of adoption and establishment factors | Surveys of generic agents (with no organization of industrial cases) |
| `02-software-and-it-operations` | Software Development and IT Operations | Coding/test support in enterprise development, legacy modernization, incident response and automation of DevOps / IT operations | Performance evaluation using only public benchmarks (with no verification in a field / enterprise environment) |
| `03-enterprise-knowledge-work` | Enterprise Knowledge, Documents, and Business Support | Internal search and knowledge use, document processing workflows, knowledge work such as research and planning, business support for HR, procurement, and administrative departments | Single-shot RAG / summarization applications with no agent loop |
| `04-customer-and-commerce` | Customer Support, Sales, and Commerce | Contact centers, customer support, customer success, sales and marketing, EC customer support and operations support | Generic consumer-facing chatbots (with no verification as a business process), papers whose main target is a retailer's product/store operations (`10`) |
| `05-manufacturing-supply-chain-logistics` | Manufacturing, Supply Chain, and Logistics | Production planning, quality inspection, equipment maintenance, field work support, supply, inventory, warehouse, and delivery planning | Robot control in simulation not tied to equipment or business operations |
| `06-energy-infrastructure-mobility` | Energy, Infrastructure, and Mobility | Power and energy operations, communications network operations, transport and mobility, construction, agriculture, and other field operations | Prediction models for individual domains that involve no agent-based execution of business tasks |
| `07-healthcare-and-life-sciences` | Healthcare and Life Sciences | Support for diagnosis and hospital operations, medical administration, clinical workflows, R&D processes in pharmaceuticals and life sciences | Model evaluation based only on diagnostic accuracy (with no embedding into business processes / expert evaluation) |
| `08-finance-insurance-legal-public` | Finance, Insurance, Legal, and Public Sector | Business processing and review in finance and insurance, legal and compliance work, regulatory responses, business operations of administrative and public services | Single-task predictions such as market prediction, with no agent work |
| `09-deployment-evaluation-governance` | Deployment, Operations, Evaluation, and Governance | Production deployment experience, field evaluation and monitoring, human-in-the-loop design, safety, security, and compliance, operations for cost and reliability | Generic AgentOps / MLOps not tied to a specific industry use |
| `10-retail` | Retail | Store operations, product planning and merchandising, store ordering, inventory, and display, pricing and promotion planning and operations, EC store operations, in-store work support | Papers whose main contribution is customer support, sales, or marketing itself (prioritize `04`), papers whose main contribution is overall logistics / supply chain (`05`) |

## Classification of `industry` (frontmatter)

Enter one main target industry for the paper. For cross-industry research spanning multiple industries, use `cross-industry`.

`software-it`, `enterprise-services`, `customer-commerce`, `retail`, `manufacturing`, `supply-chain-logistics`,
`energy`, `infrastructure-telecom`, `transport-mobility`, `construction`, `agriculture`,
`healthcare`, `life-sciences`, `finance`, `insurance`, `legal`, `public-sector`, `cross-industry`

## Tag list (cross-cutting themes)

`survey`, `case-study`, `field-study`, `pilot`, `production-deployment`, `industry-collaboration`,
`multi-agent`, `tool-use`, `rag-agent`, `coding-agent`, `human-in-the-loop`,
`evaluation`, `reliability`, `security`, `privacy`, `compliance`, `cost-optimization`, `roi`,
`robotics`, `digital-twin`, `legacy-modernization`, `customer-support`, `document-workflow`

- Apply an adoption stage (`pilot`, `production-deployment`, etc.) only when it could be confirmed in the abstract / full text.
- Express industry classification with the `industry` field, not in `tags`.

## Adding or changing domains

- Add a new domain to this file only when "there are multiple papers of the same kind, and they cannot be expressed with tags".
- Do not rename a domain once papers have been placed in it (if renaming, move all files and update the frontmatter at the same time).
