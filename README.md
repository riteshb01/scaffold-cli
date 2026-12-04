# scaffold-cli

> Start a new project with one command. It creates the folders, starter files, and a first git commit for you.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)

```bash
scaffold new my-api --type flask
```

---

## Install

Requires Python 3.10+.

```bash
git clone https://github.com/riteshb01/scaffold-cli.git
cd scaffold-cli
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

> Run `source .venv/bin/activate` again each time you open a new terminal.
> Seeing `externally-managed-environment`? You skipped the `venv` steps above.

---

## Usage

```bash
scaffold new <name> --type <template>   # create a project
scaffold list                           # show templates
```

| Option | What it does |
|--------|--------------|
| `--type` | Template to use (required) |
| `--output`, `-o` | Folder to create the project in (default: current folder) |
| `--code` | Open the project in VS Code when done |

**Examples**

```bash
scaffold new my-api   --type flask
scaffold new my-app   --type nextjs --code
scaffold new my-tool  --type python-cli -o ~/projects
scaffold new my-site  --type django
```

---

## Templates

| Template | What you get |
|----------|--------------|
| `flask` | Flask app with a `/` and `/health` route, `requirements.txt`, `.env.example` |
| `nextjs` | Next.js + TypeScript app with a home page and layout |
| `python-cli` | Installable command-line tool (`pip install -e .`, then run `my-tool`) |
| `django` | Django project with a `core` app, templates, static files, and a test |

Every project also gets a `README.md`, a `.gitignore`, and a first git commit.

---

## Contributing

Contributions are welcome! See the [Contributing Guide](./CONTRIBUTING.md), including how to add your own template.

- [Report a bug or suggest a feature](https://github.com/riteshb01/scaffold-cli/issues)
- Star the repo if you find it useful ⭐

---

## License

[MIT](./LICENSE) © [Ritesh Bastola](https://github.com/riteshb01)
