# Ink Game Workspace

Ink stories (Inkle's narrative scripting language, https://github.com/inkle/ink). Each subfolder is its own git repo, published through IF Hub.

## Authoring

- Source: `<story>.ink` (`source =` in `ifhub.conf`)
- Compiled story: `<story>.json` (`binary =` in `ifhub.conf`). Commit it; the build falls back to it when no compiler is installed.
- Config: `ifhub.conf` with `engine = ink`.

## Build

```bash
python tools/build.py <game> [--force]
```

Compiles the `.ink` with inklecate when Inky is installed (`tools/web/setup_ink.py` lists the paths it checks), otherwise uses the committed `.json`. Writes `play.html` from `tools/web/templates/play-ink.html` with the story inlined (ink.js from a CDN) and copies `theme-listener.js` next to it so hub themes apply.

## Game structure

```
<game>/
├── ifhub.conf
├── <story>.ink
├── <story>.json
├── play.html                 # generated
├── theme-listener.js         # generated
└── index.html, source.html   # written by the hub's ship.py
```

## Publish

```bash
python C:/code/ifhub/tools/ship.py <game>
```

Contract: `C:\code\ifhub\docs\publishing.md`.
