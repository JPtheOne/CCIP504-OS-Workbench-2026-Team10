# CCIP504 · OS Workbench
**Operating Systems and System Programming · Fall 2026**

Submit your team's public project here through **one fork and one pull request per team**. The complete project brief is maintained in [`site/index.html`](site/index.html), covering T01–T25, E26, submission and the live demo. The website is not published until the instructor explicitly releases it.

> This repository, forks and pull requests are public. Keep student numbers, names, private email addresses, personal work logs, E26 notes, secrets and local machine details out of commits and PRs. Check your Git author information before pushing. Keep the complete ZIP required by the brief for the private course submission channel.

## Submit in five steps

1. One team member clicks **Fork** and creates a copy under their account. Coordinate in that fork. You do not need write access to this course repository.
2. In your fork, create a branch such as `team-01`. Replace 01 with your team number throughout.
3. Put all project files inside **`submissions/team-01/`**. Include source, dependencies, helper, test inputs, a README with exact run/test/reset/stop commands, and sanitized CSV or JSON results with trace references. Include failures and raw benchmark data. Keep all other paths unchanged.
4. Push to your fork. Open **Contribute → Open pull request**, targeting this repository's default branch. Title it **[Team 01] OS Workbench**. Fill in the checklist and confirm the changed files belong to your team.
5. Keep the PR open. Push fixes to the same branch. Record the final commit SHA and PR link in the private ZIP so the instructor can match your demo to your submission.

### Example using Git

After cloning your fork, run these commands from its root. Copy your project into the new directory before staging.

```bash
git switch -c team-01
mkdir -p submissions/team-01
# Copy the project files now.
git add submissions/team-01
git diff --cached --stat
git commit -m "Submit Team 01 OS Workbench"
git push -u origin team-01
git rev-parse HEAD
```

## Before the live demo

- Check the instructions on a clean installation. Do not commit virtual environments, build directories, credentials or raw private logs.
- Prepare a 10–12 minute live demo. Each student presents a different E26 experiment in 30 seconds.
- Keep your 1–2 page report, named contributions, individual notes and time records in the private ZIP. Include AI use and verification where applicable.
- If any material cannot be shared publicly, contact the instructor privately before uploading it.

[View team pull requests](https://github.com/bbyuksel/CCIP504-OS-Workbench-2026/pulls)

## Instructor publication controls

- [Release instructions](docs/RELEASE.md)
- [Validate or publish workflow](../../actions/workflows/pages.yml)
- Editing or pushing files does **not** publish the website.
- Run the workflow with `validate` to check Pages configuration and prepare the exact deployment artifact without deployment.
- Only an explicit run with `publish` from `main` deploys the website.

