# Workflow for adding a paper

The procedure for adding one new paper is as follows.

1. Check the mandatory conditions and checklist in `docs/inclusion-criteria.md`.
2. Fetch the arXiv abs page and confirm `arxiv_id` / title / authors / year / version.
3. Check for duplicate `arxiv_id` values in `papers/index.yaml` and under `papers/`.
4. Decide one primary domain and one `industry` according to the decision rules in `docs/taxonomy.md`.
5. Copy `templates/paper.md` to create `papers/<domain>/<arxiv-id>-<slug>.md`, and fill in the frontmatter and body text.
   Write the adoption stage (PoC / pilot operation / production operation, etc.) only when it could be confirmed.
6. Run `python3 scripts/build_index.py` to regenerate `papers/index.yaml` and the README paper list.
7. Run `python3 scripts/validate.py` to validate duplicates, required fields, and link consistency.
