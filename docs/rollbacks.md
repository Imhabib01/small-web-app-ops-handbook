# Rollbacks

Rolling back code is safe when the old code still understands the current database. It becomes risky when a deploy also changed the data.

## Code and data move separately

Code can be replaced: you can put yesterday's version back. Data cannot be treated that way, because users have been adding to it since the deploy. Restoring yesterday's backup removes today's orders and sign-ups.

So the rule is: **roll back the code, and leave the database where it is.** Restoring a backup is for lost or damaged data, not for a broken page.

## Make deploys reversible

- Give each release a label, and keep the previous build or image.
- Deploy the previous build itself where possible. Rebuilding old code can pull in different dependencies.
- Keep settings for each release. An old version may need a variable you have since removed.

If you deploy from a Git branch, undo a bad commit with a new one:

```bash
git revert <commit>
git push
```

This keeps the history intact, unlike a forced push. Reverting a merge commit needs the extra `-m` option.

## Change the database in steps

Suppose you want to rename the column `name` to `full_name`. Renaming it in one deploy breaks the old code at once. Spread the work over several releases:

| Release | Database | Code | Can you roll back one release? |
|---|---|---|---|
| 1 | Add `full_name`, allowing empty values | Writes both columns, reads `name` | Yes |
| 2 | Copy old values into `full_name` | Writes both, reads `full_name` | Yes |
| 3 | No change | Uses only `full_name` | Yes, to release 2; not to release 1, because `name` is now out of date |
| 4 | Remove `name` | Uses only `full_name` | Yes, to release 3 |

If `name` is required, allow empty values in it before release 3 stops writing to it.

Wait between releases until you are confident you will not need to go back. Take a backup before the step that removes a column.

## Should you run the down migration?

Many frameworks can reverse a migration. Read it before you run it. Reversing "add a column" means dropping that column, along with everything users have saved in it. An unused extra column usually does no harm, so leaving it in place is often the safer choice.

## Roll back or fix forward?

Roll back when the cause is unclear, or when the previous version works with the current database. Fix forward when the old code cannot read the new data, or when the fix is tiny and already tested.

## After the rollback

1. Check the version on the health endpoint.
2. Test one real action, such as signing in or saving a form.
3. Look for records written by the bad version that need repair.
4. Pause automatic deploys, so the same commit does not go out again.
