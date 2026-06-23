# correlation-manim
The Manim code and script for a video trying to graphically explain correlation

## Initial Setup
uv venv
source .venv/bin/activate

`uv pip install -r requirements.txt` (or if you want my exact setup, `uv pip install -r requirements.lock`)

NOTE: You may need some other things. I had to run `brew install cairo pkg-config`.

Froze with `uv pip freeze > requirements.lock`.

## Run

manim -pql main.py DrawCircle
