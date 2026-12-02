# Production readiness checklist

Use this checklist before merging the rebuild into production.

## Content and recruiter experience
- [ ] Verify every project description, role, stack, status and outcome against its actual repository.
- [ ] Replace stock imagery with real screenshots where available; retain placeholder labels otherwise.
- [ ] Confirm portrait image quality, crop, alt text and mobile rendering.
- [ ] Confirm all CVs are current and consistent.
- [ ] Verify GitHub, LinkedIn, demo and contact destinations.

## Functional QA
- [ ] Test navigation, project filters, project dialogs and case-study links.
- [ ] Test interactive demos on current desktop and mobile browsers.
- [ ] Verify keyboard navigation, focus visibility, dialog dismissal and reduced-motion behaviour.
- [ ] Test the contact email handoff and provide a direct email fallback.
- [ ] Test GitHub API failure, empty and rate-limited states.

## Accessibility
- [ ] Run an automated accessibility scan on key pages.
- [ ] Manually test keyboard-only navigation and visible focus.
- [ ] Check heading hierarchy, labels, contrast, alt text and screen-reader announcements.
- [ ] Check zoom and reflow at 200% and small viewport widths.

## Performance
- [ ] Compress and correctly size portrait and project images.
- [ ] Confirm lazy loading and reserved image dimensions.
- [ ] Test mobile performance and avoid unnecessary third-party scripts.
- [ ] Review font loading and system-font fallback.

## Security and privacy
- [ ] Confirm no API keys, tokens or private credentials exist in client files or Git history.
- [ ] Add a privacy notice before enabling analytics or collecting personal data.
- [ ] If a server-side contact form is added, implement validation, spam protection and retention rules.
- [ ] If live AI is added, use a secured backend, server-side secrets, rate limits, input/output limits and abuse monitoring.
- [ ] Review third-party image, font and API dependencies.

## Deployment and rollback
- [ ] Wait for GitHub Actions checks to pass.
- [ ] Review the Vercel preview on desktop and mobile.
- [ ] Confirm production environment variables and domain configuration.
- [ ] Merge only after review and approval.
- [ ] Verify production after deployment and retain the previous deployment for rollback.

## Verification boundary
The included Python smoke check only parses HTML, detects duplicate IDs and checks local href/src references. Passing it does not establish full functionality, accessibility, security, performance or production readiness.
