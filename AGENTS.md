<!-- project-scaffold:begin -->
# notes-to-video
Local-first tool that turns study notes into a narrated, captioned MP4 using on-device LLM, diffusion and TTS models

## Commands
- Setup: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt` (large: torch, TTS, diffusers; needs `ollama pull llama3.1:8b`)
- Run: `.venv/bin/python app.py` (FastAPI on http://localhost:8000, docs at `/docs`)
- Test: `.venv/bin/python test_api.py` (manual script, needs the server running; not pytest)
- Syntax check: `python3 -m py_compile *.py utils/*.py`

## Conventions
- Flat layout: modules sit at the repo root (`app.py`, `pipeline.py`, `llm_client.py`, `tts_client.py`, `image_generator.py`, `video_assembler.py`) plus `utils/`. Model choices live in `config.py`.
- Add dependencies by pinning them in `requirements.txt`. No `uv`, no `pyproject.toml` here.
- Generated media (`output/`, `*.mp4`, `*.wav`, `models/`) is gitignored.
<!-- project-scaffold:end -->
