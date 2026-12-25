# Finance Core Spec

A specification for an AI-first, API- and MCP-driven accounting and finance platform for Indian small and medium businesses: one ledger kernel, compliance as versioned rule packs, multi-branch and multi-company operation, and every operation open to people and to agents.

**Read it online:** https://javajack.github.io/erp/

## What is here

| Folder | Contents |
|---|---|
| `docs/` | The specification site (Astro + Starlight). Content is Markdown under `docs/src/content/docs/` |
| `research/` | The research behind it: topic notes, claims ledgers with sources and quotes, machine checks, audits and the consistency review |
| `.github/workflows/` | Build and deployment to GitHub Pages |

Start with the [overview](https://javajack.github.io/erp/start/overview/), then the [validation report](https://javajack.github.io/erp/evidence/validation-report/), which says how the research was checked and what the checks cannot establish.

## Run locally

```bash
cd docs
npm ci
npm run dev      # dev server at http://localhost:4321/
npm run build    # static site in docs/dist, built for the /erp base path
```

## Caveat

The research and drafting were done with AI tools and checked as the validation report describes. It is not legal, tax or accounting advice. Confirm every rate, date and section from the notified text before building on it.

## Author

Rakesh Waghela: product manager, system architect and product builder. [LinkedIn](https://www.linkedin.com/in/rakeshwaghela)
