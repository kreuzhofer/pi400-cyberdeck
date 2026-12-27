# Build manual

[`cyberdeck-build-manual.pdf`](cyberdeck-build-manual.pdf): the whole deck step by step, with parts lists, screws and inserts.

The PDF is generated, so it is easy to change. All pictures are drawn from the design file `../screen-v1/cyberdeck_screen_v1.sc`.

## Change it

| You want to change | Do this |
|---|---|
| Texts, tips, warnings | edit `manual.yaml`, then `uv run build_manual.py --text` |
| Steps, views, which parts are shown, arrows | edit the step in `manual.yaml`, then `uv run build_manual.py --only 1.5` (one or more step numbers) |
| The design | save it in SolidCraft, then `uv run build_manual.py`: parts are exported again if the design file is newer |
| Look of the pages | `manual.css`, then `--text` |

After adding, removing or moving a step, run it without options, because the step numbers shift. Texts that mention a step number have to be changed by hand.

- **Case or swivel arm changed?** Update them in the screen assembly first (`../screen-v1/ref/`), because the manual reads only that file.
- **Screws and inserts** find their holes in the design themselves (`hardware:` in `manual.yaml`: part, hole radius, direction, how many). If the number of holes no longer matches, the build stops and says which item is wrong.
- **The totals** in the parts lists are counted from the steps.
- **Bought parts** (Pi 400, screens, bearings, cables) are simple shapes drawn in `build_manual.py`, no third-party models.

Needs [uv](https://docs.astral.sh/uv/), SolidCraft's `solidcraft-cli` (path in `manual.yaml` or `SOLIDCRAFT_CLI`) and Edge or Chrome. `build/` holds temporary files and is not in git.
