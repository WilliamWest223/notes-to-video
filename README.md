# Notes → Video (local-first)

Feed it messy study notes and get back a narrated, captioned study video, all
running **on your own machine**. There's no cloud LLM, no outside TTS service,
and no API keys. A local language model organizes the notes, a local diffusion
model paints each scene, a local neural voice reads the script, and everything
gets put together into a 1080p MP4.

Built by William West. I wanted to see if I could stand up a full generative AI
stack end to end without renting one.

## How it works

A FastAPI service runs the job in four stages, and you can re-run any stage on
its own:

```
notes ─▶ [A] organize ─▶ [B] script + image prompts ─▶ [C] narrate ─▶ [D] assemble ─▶ video.mp4
            Llama 3.1        Llama 3.1                   XTTS v2        MoviePy
                                   │
                                   └─▶ Stable Diffusion paints each scene
```

- **Stage A, organize.** A local LLM (Llama 3.1 8B via [Ollama](https://ollama.com))
  turns unstructured notes into clean sections with titles. The output is forced
  into strict JSON and validated, and a deterministic stub keeps the pipeline
  working even if no model is loaded.
- **Stage B, script and images.** The LLM writes a narration script and an image
  prompt for each screen, and Stable Diffusion 2.1 renders each background
  locally.
- **Stage C, narrate.** XTTS v2 generates the voiceover on your device.
- **Stage D, assemble.** MoviePy combines the backgrounds, captions, and audio
  into a 1920×1080, 30 fps MP4.

## Why local-first

Every model runs on your machine, so your notes never leave it and the whole
thing works offline. Each model can be swapped out in `config.py`. Hosted
providers aren't wired up yet: `llm_client.py` has a commented-out stub where one
could go.

## Stack

`Python` · `FastAPI` · `Ollama (Llama 3.1 8B)` · `Stable Diffusion 2.1
(diffusers)` · `XTTS v2 (Coqui TTS)` · `MoviePy`

## Running it

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt

# local models (recommended):
ollama pull llama3.1:8b        # LLM
# Stable Diffusion + XTTS download on first run

python app.py                  # http://127.0.0.1:8000  (Swagger at /docs)
```

Notes: use Python 3.10 or newer (needed by `coqui-tts` and `transformers` 5). The server binds
to `127.0.0.1`; set `HOST=0.0.0.0` to expose it, and `CORS_ORIGINS` (comma-separated)
to allow extra browser origins. If any stage falls back (stub LLM output, silent
audio, placeholder images), the response status is `degraded` and
`metadata.degraded` lists what happened.

Generate a video:

```bash
curl -X POST http://localhost:8000/api/generate-video \
  -H "Content-Type: application/json" \
  -d '{"notes": "Newton'\''s three laws of motion...", "style": "study"}'
```

Model choices (LLM, diffusion, TTS, GPU on or off) all live in `config.py`.

## Layout

```
app.py              FastAPI entrypoint + routes
pipeline.py         the four-stage orchestration
llm_client.py       local LLM calls, JSON mode + fallbacks
image_generator.py  Stable Diffusion scene rendering
tts_client.py       XTTS v2 narration
video_assembler.py  MoviePy compositing
config.py           models, resolution, styles — all tunable here
```
