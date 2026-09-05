# Ink workspace

Tooling for the [Ink](https://github.com/inkle/ink) stories shown on [IF Hub](https://johnesco.github.io/ifhub/). Each story is its own repository that sits next to this one on disk (ignored here); this repo holds only what builds them.

```bash
python tools/build.py <game>        # compile with inklecate if installed, ink.js player
```

`build.py` compiles the `.ink` source when Inky's `inklecate` is present, otherwise uses the committed `.json`, then writes a self-contained `play.html` with the story inlined and the hub's theme listener alongside. The finished folder is then published by IF Hub's `ship.py`.

- `tools/build.py`, `tools/web/setup_ink.py`, `tools/web/templates/play-ink.html`
- `CLAUDE.md` — authoring notes and the folder layout

The folder contract a game must meet is documented in the ifhub repo under `docs/publishing.md`.
