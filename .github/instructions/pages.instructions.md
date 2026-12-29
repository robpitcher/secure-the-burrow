---
applyTo: "_config.yml,_includes/**,site/**"
---

# GitHub Pages site

- Pages publishes from a branch (`main`, `/ (root)`) with its built-in Jekyll and the just-the-docs theme. There's no workflow file and no second copy of the content. Publishing is optional for each delivery.
- `_config.yml` holds the nav (titles, order, parents) as path-scoped `defaults`, so content files stay free of front matter. Only the nav group pages in `site/` have front matter.
- Don't hard-code the repository URL or org. Use `site.github` values from jekyll-github-metadata, as `_includes/header_custom.html` does for the repository and Issues links.
- The site shows learner guides and the organization checklist only. Keep `docs/facilitator-guide.md` and every `modules/*/facilitator.md` in `exclude`, because they hold answer keys. `modules/_template/` stays unpublished because Jekyll skips folders that start with `_`.
- Keep `CONTRIBUTING.md`, `SECURITY.md` and `SUPPORT.md` in `exclude`. They're for github.com and use relative links, such as `../../issues`, that only work there. The site links to Issues from the header.
- Jekyll treats double-brace and brace-percent text as Liquid. Wrap it in a raw block hidden in HTML comments, as in M5 Lab 3.
- A nav entry's `parent` must match the parent page's title exactly, including any 🚧 marker.
- After content or config changes, check that the site builds and that links work.
