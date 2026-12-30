# Campus Compass

A static opportunity and learning dashboard tailored to BSc Computer Science students in India. The site displays recent leads gathered by Google News RSS searches. The original search result link and publication date are shown; verify deadlines, eligibility and legitimacy with the linked organisation.

## Automatic updates

`.github/workflows/update-feed.yml` runs every six hours and can also be started manually from the GitHub Actions tab. It runs `scripts/update_feed.py`, which reads the configured RSS searches and writes `opportunities.json`. GitHub Pages serves that JSON with the site. The first run happens after the repository is pushed and the workflow is enabled.

## Deploy on GitHub Pages

1. Create a GitHub repository and push the contents of this folder to its default branch.
2. In repository **Settings → Pages**, choose **GitHub Actions** as the build and deployment source.
3. In **Actions**, enable workflows and run **Update opportunity feed** once. The site deployment workflow publishes the page.
4. Open **Settings → Pages** for the permanent `github.io` address. Add that address to browser bookmarks for access from any device.

The included workflow deploys the static site and refreshes its public feed. No server or paid database is needed. GitHub Actions scheduled jobs can be delayed, so updates are periodic rather than real-time.

## Local preview

Open `index.html` directly for the layout. The automatic JSON feed loads when served from a local web server or GitHub Pages; opening the file directly may block that fetch in the browser.

## Feed scope

Search feeds can contain noisy or outdated results and do not guarantee that a listing is open or that a BSc CS student qualifies. This is a lead finder, not an application or deadline verification service. The opportunity cards link to original pages and make no promises about eligibility.
