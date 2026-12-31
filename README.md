# Small Web App Operations Handbook

Short, practical notes for people who run a small web app without a dedicated operations team. The handbook covers three habits that make a bad deploy less stressful: useful health checks, a fixed order for reading logs, and rollbacks that leave your data alone.

It is written for one app, one database and a team of one to five people. If you run dozens of services, you will need more than this.

## What is inside

| Page | Question it answers |
|---|---|
| [Health checks](docs/health-checks.md) | What should a health endpoint test, and what should it return? |
| [Logs after a deploy](docs/logs-after-a-deploy.md) | The new version is failing. Where do I look first? |
| [Rollbacks](docs/rollbacks.md) | How do I go back to the old code without losing new data? |
| [Incident checklist](docs/incident-checklist.md) | What do I do, in order, while the site is down? |

There is also a small runnable example in `example/`. It is a Python web server with two health endpoints, a SQLite database and structured logs. It uses only the Python standard library, so there is nothing to install.

## Run the example

You need Python 3.9 or newer.

```bash
cd example
python3 app.py
```

In a second terminal:

```bash
curl -i http://127.0.0.1:8000/livez
curl -i http://127.0.0.1:8000/readyz
```

Both return `200` and a small JSON body. To see a failure, stop the server and start it with a database path that cannot be opened:

```bash
DB_PATH=/no/such/folder/app.db python3 app.py
```

Now `/livez` still returns `200`, because the process is running, while `/readyz` returns `503`, because the app cannot do its job. That difference is the subject of the first page. On Windows, set `DB_PATH` with your shell's own syntax.

Run the tests with:

```bash
cd example
python3 -m unittest -v
```

## Build the documentation

The pages are plain Markdown, built with MkDocs:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r docs/requirements.txt
mkdocs serve
```

MkDocs prints a local address where you can read the handbook. Before you open a pull request, run `mkdocs build --strict`, which turns warnings, such as links to missing pages, into errors.

The `.readthedocs.yaml` file tells Read the Docs how to build the same site.

## How to adapt it

Copy the pages into your own repository and change them. Three edits are worth making straight away:

1. Replace the example endpoints with the paths your app really uses.
2. Write your actual deploy and rollback commands into the rollback page.
3. Add the names of the people to contact to the incident checklist, along with where your backups are stored. Never write passwords or keys there.

Then practise once. Deploy a harmless change, roll it back, and note every step the handbook missed. A page nobody has tried is only a guess.

## Contributing

Corrections and clearer wording are welcome. Please keep each page short enough to read during an incident, and avoid advice that only works with one hosting provider. If you change the example, add or update a test for it.

## License

MIT. See [LICENSE](LICENSE).

Disclosure: I work at Hostwares.
