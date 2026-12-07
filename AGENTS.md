# Research Notes

This is a public, static Chinese reading site, published by GitHub Pages from `main` at the repository root.

## Content and navigation

- Reserve `index.html` for the homepage and article catalog. Each article has its own stable root-level HTML path.
- Add every new article to `catalog.json`, choosing one primary category from the existing five. Change categories only when requested or clearly needed; update the catalog rather than maintaining separate hard-coded category lists.
- Run `python3 scripts/build_index.py` after adding articles, changing category metadata, or editing the homepage template. Commit the generated `index.html` and updated article navigation along with the source files.
- Edit homepage structure and styling in `templates/index.template.html`; do not hand-edit the generated homepage.
- Keep published article URLs stable. Keep the legacy fragment compatibility in the homepage when changing it.
- Verify that every catalog entry points to an existing article, and each article links back to the homepage. The homepage must retain readable article links without JavaScript.

## Public content

- Publish only files the user has authorized for public sharing. Do not automatically import email contents, private knowledge-base records, account information, financial documents, or family records.
- Preserve source links, authorship, and qualifications distinguishing research, interpretation, and examples.
- Keep assets local or embedded; no trackers, external font services, or build dependencies are needed.

## Deployment

- Preserve `.nojekyll`.
- Changes to `main` publish automatically. Verify deployment and live pages before reporting success.
