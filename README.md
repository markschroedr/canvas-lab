# Canvas Lab

Tiny local design canvas inspired by Claude Design.

Use Codex or Claude Code to wireframe directly in files. The browser is just the viewer: chat on the left, canvas/page preview on the right.

![Canvas Lab interface preview](docs/interface-preview.png)

## Why

Wireframing with a coding agent normally means pasting screenshots back and forth. Canvas Lab removes that loop. The agent writes plain JSX files in the project folder and the browser shows the result next to the chat. Everything runs on your machine.

## Start

Double-click `start.command`.

Requirements:

- Python 3 for the local server.
- Codex CLI or Claude Code CLI only if you want the chat to edit files.

Or:

```sh
python3 bridge/server.py
```

Open:

```txt
http://127.0.0.1:8787/core/canvas.html?project=default
```

## Structure

```txt
core/       shared viewer
bridge/     local codex/claude bridge
projects/   design projects
```

Inside a project:

```txt
AGENTS.md
DESIGN.md
canvas.jsx
components/
chats/
```

Agents mostly edit `canvas.jsx` and `components/*.jsx`.

Canvas mode is for flows/variants. Page mode is for one fullscreen responsive page.

Use `Export` in the top bar to download a standalone HTML viewer or open a print/PDF view.
