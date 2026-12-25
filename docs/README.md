# Finance Core Spec site

Astro + Starlight site for the specification. Content lives in `src/content/docs/`; the sidebar is generated from the folders listed in `astro.config.mjs`.

```bash
npm ci
npm run dev      # http://localhost:4321/
npm run build    # output in dist/, with links prefixed for the /erp base path
npm run preview  # serve the built site at http://localhost:4321/erp/
```

Content pages link to each other with root-absolute paths such as `/core/ledger-kernel/`. The dev server runs at the root, and the build prefixes those links with the base path (see `baseLinks` in `astro.config.mjs`).
