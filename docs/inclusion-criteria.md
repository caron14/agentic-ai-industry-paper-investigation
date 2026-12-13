# Inclusion criteria

## Mandatory conditions (register only papers meeting all of these)

1. **It is an arXiv paper**: its existence can be confirmed at `https://arxiv.org/abs/<id>`, and it is accessible to anyone.
2. **Agentic AI is the main theme**: research in which an agent based on an LLM or similar runs a loop of multi-step planning, tool use,
   environment/system operation, and result verification, and autonomously executes business tasks.
   Single-shot prompt generation, classification, summarization, or RAG (with no agent loop) is not in scope.
3. **Industrial use is the main theme**: application, deployment, demonstration, case study, or field evaluation
   for actual industrial work, field operations, or organizational processes is a main contribution (see the checklist below).
4. **It is not a duplicate**: the same `arxiv_id` does not already exist in `papers/index.yaml`.

## Definition of "industrial use"

In this repository, industrial use means research targeting embedding into the practical work of companies and organizations, field work, production/operations processes,
expert workflows, and the like. It is not mandatory that the authors belong to industry.
Even academic research can be in scope if field data, business processes, system integration, expert evaluation,
or a field demonstration can be confirmed in the abstract page (or, if necessary, the full text).

Conversely, a statement in the summary that something is merely "expected to be applied to ..." is not considered industrial use.

## Checklist (judge from the title and abstract on the abs page; check the full text if necessary)

- [ ] Is it Agentic AI with an agent loop (planning / tool use / environment operation / verification and retry)?
- [ ] Is the target specified as an actual business, field, or organizational process (job type, workflow, equipment, customer support, etc.)?
- [ ] Is there evidence of an industrial context? (any of: field data, deployment cases, enterprise system integration, expert evaluation,
      evaluation in a real operating environment, management/operational metrics)
- [ ] Is it not completed solely by a generic benchmark or evaluation in a laboratory environment?
- [ ] Is it not a paper whose main contribution is generic operations management (AgentOps / MLOps, etc.) not tied to a specific industrial use?

## Exclusion examples

- Proposals to improve generic agent reasoning, memory, or tool use, or benchmark proposals,
  with no verification or cases in an industrial field / business context (e.g., papers with only a benchmark for a general environment)
- Things targeting only consumer-facing assistants, games, or simulation environments
- Things that are not LLM-based Agentic AI, such as classical reinforcement learning agents
  (however, research tying industrial field robots/equipment to planning/instructions from an LLM agent can be in scope)
- Framework / SDK proposals with only toy demos or laboratory benchmarks and no industrial cases
- Applying an LLM as a classifier, extractor, or generator to industrial data, with no agent loop
- Papers that merely mention "potential applications" in industry, without specifying a business problem, field, or evaluation
- Conferences, journals, corporate blogs, and white papers other than arXiv (out of scope even if open access)
- Opinion or outlook papers with no evidence (surveys of industrial applications are in scope as `01-foundations` only when they systematically organize
  knowledge from cases, implementations, and evaluations)

## Search query examples

Combine the following to search arXiv, and run the above checklist on the abs page.
Mechanical candidate collection can also use `scripts/arxiv_search.py` (arXiv API).
Treat the results as candidates, and adopt a paper only after verification on the abs page and judgment against the above checklist.

- Common core: `all:"agentic AI"`, `all:"AI agent"`, `all:"LLM agent"`, `all:"multi-agent" AND all:LLM`
- Industry modifiers: `all:industry`, `all:industrial`, `all:enterprise`, `all:workplace`,
  `all:production`, `all:deployment`, `all:"case study"`, `all:"field study"`, `all:business operations`
- Domain-specific: `coding agent` (enterprise development), `customer support`, `manufacturing`, `healthcare`, `finance`,
  `supply chain`, `IT operations`, `document processing`, etc.

## Handling of adoption stages

Adoption stages differ by paper (PoC / pilot operation / production operation, etc.).
In frontmatter and body text, apply tags such as `production-deployment`,
`pilot`, `case-study`, and `field-study` only to the extent confirmed in the abstract / full text, and state explicitly when something is unconfirmed.

## About licensing

arXiv publication means "readable by anyone", but redistribution licenses differ by paper.
This repository avoids this issue by including no full text or PDFs and recording only links.
