# Incident checklist

Print this page or keep a copy outside the app it describes. Work from top to bottom.

## First five minutes

- Write down the time and what users see.
- Open the site from another network. Is it down for everyone?
- Check `/livez` and `/readyz`. Note the version.
- Ask: what changed last? Think of deploys, settings, DNS, certificates and database changes.
- Choose one person to make changes. Everyone else observes and reports.

## Find the layer

- **The name does not resolve:** check DNS and the domain's expiry date.
- **Certificate warning:** check its expiry date and the domains it covers.
- **502 or 504:** check whether the app is running and which port it uses.
- **500:** read the application log.
- **Slow, no errors:** check CPU, memory, disk space and database queries.

## Get users working again

- Save the current logs.
- If a deploy caused it, roll back the code. Do not restore the database.
- If data is being damaged, stop writes first, then take a backup of the current state.
- Change one thing at a time, and write down each change with its time.
- Tell users what is affected and when you will post the next update.

## Confirm the fix

- `/readyz` returns `200` with the expected version.
- One real user action works from start to finish.
- The error has stopped appearing in the logs.

## Within two days

- Write half a page: what happened, how you noticed, what fixed it.
- Add one check, alert or test that would have caught it sooner.
- Correct any step on this page that was wrong or missing.

## Fill in before you need it

| Item | Where to find it |
|---|---|
| Who can deploy | |
| Rollback command | |
| Log location | |
| Latest tested backup | |
| Domain and DNS account owner | |
| Hosting support contact | |

Record where things are, never the passwords themselves.
