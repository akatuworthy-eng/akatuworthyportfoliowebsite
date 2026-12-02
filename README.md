# Akatu Worthy — Portfolio

A responsive personal portfolio for a software developer and AI engineering trainee. The site documents projects, learning progress, technical experiments and verified public development activity.

## Preview and deployment

- Production domain: https://akatutech.vercel.app
- Source repository: https://github.com/akatuworthy-eng/akatuworthyportfoliowebsite
- Production branch: `main`
- Recent production updates are merged into `main`; feature branches are for review and should not be treated as the live production source.

The rebuild branch is intended for preview and review. Merge it into the production branch only after the production-readiness checklist has been completed.

## Features

- Responsive portfolio and recruiter overview.
- Project archive, project detail dialogs and case-study content.
- General, AI Engineering and Software Engineering CV pages.
- Browser-only prompt workbench, curated portfolio Q&A/retrieval examples, agent workflow visualiser, prompt structure comparison and manually entered evaluation comparisons.
- GitHub public activity, repository commits and latest Actions workflow status.
- Engineering journal, API design reference, changelog and contact email handoff.
- Light/dark theme, keyboard navigation, reduced-motion support and SEO metadata.

## Accuracy boundaries

- Portfolio Q&A and retrieval examples use a small static knowledge set; they are not hosted LLM or production RAG services.
- Agent flows and the API endpoint example are illustrative; they do not call external tools or a live API.
- Model/evaluation comparisons calculate values entered by the visitor; they do not validate the source experiment.
- GitHub data is retrieved from the public API and can be affected by availability or rate limits.
- Contact form prepares a mailto message; it does not submit to or store data on a server.
- Project statuses and skill labels describe learning/project context and should not be interpreted as employment claims or verified production uptime.

## Local development

No build step is required. From the repository root:

```bash
python3 -m http.server 8000
```

Open http://localhost:8000.

## Quality checks

The GitHub Actions workflow runs a lightweight static-site smoke check on pushes and pull requests. It checks HTML parsing, duplicate IDs, and references to local assets. This is not a full browser, accessibility, security, or functional test suite.

See:
- [Production readiness checklist](PRODUCTION_READINESS.md)
- [Changelog](CHANGELOG.md)

## Privacy and security

The static site does not process contact form submissions on a server. Do not add private API keys to browser JavaScript or commit secrets. Any future live AI feature must call a secured backend with server-side credentials, rate limits, input limits, logging safeguards and a documented privacy policy.
