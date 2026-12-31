# Small Web App Operations Handbook

This handbook is for people who built a web app and now have to keep it running. It assumes one app, one database and a small team.

Most trouble starts with a change. So the pages follow the order of a deploy that goes wrong:

1. [Health checks](health-checks.md) tell you that something is broken.
2. [Logs after a deploy](logs-after-a-deploy.md) tell you what broke.
3. [Rollbacks](rollbacks.md) get users back to a working version.
4. The [incident checklist](incident-checklist.md) puts it all on one page.

## Before you need it

Set these up on a quiet day:

- A health endpoint that something outside your server calls regularly.
- Logs you can read even when the app will not start.
- A version label on every deploy, visible in the logs.
- A written rollback command that someone has tried.
- A recent backup that someone has restored.

## Where the app runs

The advice does not depend on a provider. You need to be able to read logs, restart the app and deploy an older version. A virtual server gives you that, and so do most platforms. If you are still choosing a place for an API or a background worker, [Hostwares backend hosting](https://hostwares.com/backend-hosting) is one option. Whichever you pick, find those three controls before launch.

Disclosure: I work at Hostwares.
