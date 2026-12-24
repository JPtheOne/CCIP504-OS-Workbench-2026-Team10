# Instructor release instructions

## Prepared state

The guide is in `site/index.html`. GitHub Pages uses GitHub Actions as its publishing source. The content is self-contained and requires no hosting credentials, package installation, backend, database, or custom domain.

The source repository is public. An unpublished Pages website does not make its repository files private. The guide is a student-facing specification, not a hosted student application.

## Validate without publishing

Open **Actions → Validate or publish course website → Run workflow**.
Select branch **main** and operation **validate**. Run the workflow.
The build checks all T01–T25 and E26 entries, navigation, content conventions and JavaScript syntax. It checks the repository's Pages configuration and uploads the Pages artifact. The deploy job is skipped. Nothing is published.

Pushes and pull requests run **Verify guide (no publication)**, which has read-only repository permissions and no deployment step. Student submission directories are not included in the Pages artifact.

## The only remaining release action

After the instructor explicitly authorizes publication:

1. Open **Actions → Validate or publish course website → Run workflow**.
2. Select branch **main** and operation **publish**.
3. Run the workflow and wait for both build and deploy to succeed.
4. Open the deployment URL shown by GitHub and check the live guide.

Expected project URL after successful first publication:
`https://bbyuksel.github.io/CCIP504-OS-Workbench-2026/`

Do not treat that URL as live before a successful deployment. The first real deployment is intentionally not exercised in a validation-only run.

## Subsequent edits

Edit `site/index.html` and commit. The verification workflow checks the edit but leaves the live revision unchanged. Publish explicitly only when the updated version should be visible on the website. Use the same publish operation after restoring an earlier version if rollback is needed.

No automatic publication schedule is configured. Dates remain instructor-announced until explicitly supplied. All dates and publication requests use Europe/Istanbul time.
