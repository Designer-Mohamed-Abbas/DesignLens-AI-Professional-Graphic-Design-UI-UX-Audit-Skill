# Installation and troubleshooting

## Install in Claude (claude.ai or desktop app)
1. Keep `designlens-ai.zip` as is. Its top level is the `designlens-ai/` folder, with `SKILL.md` inside.
2. Enable code execution in your settings.
3. Go to Customize > Skills (https://claude.ai/customize/skills), upload the ZIP and turn the skill on.
4. Start a new chat, attach a design and type `/audit`. Check in Claude's thinking that the skill loaded.

## Install in Claude Code
Unzip into `~/.claude/skills/` so the file is `~/.claude/skills/designlens-ai/SKILL.md`.

## Python dependencies (running the scripts yourself)
Run inside the skill folder:

    python -m venv .venv
    source .venv/bin/activate          (Windows: .venv\Scripts\activate)
    pip install -r requirements.txt
    python -m playwright install chromium
    python scripts/report_generator.py --check

On Linux with missing system libraries: `python -m playwright install --with-deps chromium`.

Optional text finder: install the Tesseract program, then `pip install pytesseract`. For Arabic add the `ara` language data.

## Troubleshooting
| Symptom | Fix |
|---|---|
| "The playwright package is not installed" | `pip install -r requirements.txt` |
| "Chromium could not start: Executable doesn't exist" | `python -m playwright install chromium` |
| Browser download fails (proxy, offline, sandbox) | Set `DESIGNLENS_CHROMIUM` to an installed Chrome/Chromium executable, or use the HTML report and print it to PDF from your browser |
| Missing shared libraries on Linux | add `--with-deps` |
| Arabic shows as boxes in PDF | Install an Arabic font, for example Noto Naskh Arabic |
| Skill not recognised on upload | The ZIP must contain the folder, not loose files |
| Skill does not trigger | Turn it on, start a new chat, name it in the request |
| Annotation: "output must be .png" | Use a .png output name |

## What was tested
PDF export, the `--check` messages, the HTML fallback and `DESIGNLENS_CHROMIUM` were tested on Linux. `pip install -r requirements.txt` worked in a clean virtual environment; the Chromium download failed there because the test sandbox blocks it, so that step is **not verified**. Windows, macOS and the upload to claude.ai are **not tested**.
