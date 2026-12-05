# Explainimate

Describe a concept in plain words and get a short animation that explains it.

Explainimate sends your request to an LLM, which writes animation code for [Manim](https://www.manim.community). The code is rendered into a video and shown right in the chat. If the code fails, the error is sent back to the LLM so it can fix its own mistake (up to 3 tries).

**Try it online:** https://explainimate.streamlit.app

<!-- Add a short demo GIF or video here -->

## Example prompts

- Show how a point moving around a circle draws a sine wave.
- Show how gradient descent finds the lowest point of a parabola.
- Visualise how a 3x3 filter slides over a 6x6 image in a CNN.

You can also ask for changes to the last animation, like "make it slower" or "add labels". Click **New chat** in the sidebar when you switch to a different topic.

## How it works

1. You describe what you want to see.
2. The LLM (Google Gemini) writes Manim code following a set of rules.
3. The code is extracted from the reply and saved to `scene.py`.
4. Manim renders it into a 1080p video.
5. If rendering fails, the error goes back to the LLM for a fix.
6. The video is saved in the `videos` folder and shown to you.

## Setup

You need Python 3 (tested with 3.12) and a free [Gemini API key](https://aistudio.google.com/apikey).

```
git clone https://github.com/Adomino20040/explainimate.git
cd explainimate
pip install -r requirements.txt
```

Then make a copy of `.env.example`, rename it to `.env` and put your key in it:

```
LLM_API_KEY=your-gemini-api-key-here
```

Manim sometimes needs a few extra system packages. If the install gives you trouble, follow the [Manim installation guide](https://docs.manim.community/en/stable/installation.html).

## Running it

From the `src/explainer` folder:

**In the browser (chat app):**

```
streamlit run app.py
```

**In the terminal:**

```
python main.py
```

The terminal version opens each video automatically (Windows). Type `quit` to exit.

## Project structure

| File | What it does |
|---|---|
| `app.py` | The Streamlit chat app |
| `main.py` | The terminal version |
| `pipeline.py` | Asks the LLM, renders the video, runs the fix loop |
| `llm.py` | Talks to the Gemini API |
| `role.py` | The rules given to the LLM and the fix prompt |
| `extract.py` | Pulls the Python code out of the LLM's reply |
| `render.py` | Runs Manim and saves the finished video |
| `packages.txt` | System packages Manim needs on Streamlit Cloud |

## Notes

- Videos render at 1080p, which can take a while. For faster tests, change `-qh` to `-qm` in `render.py`.
- The online demo runs on Streamlit Community Cloud, so each video takes about a minute to render.

## Credits

Built with [Manim Community Edition](https://www.manim.community). Inspired by the visual style of 3Blue1Brown; not affiliated with 3Blue1Brown or the Manim project. Powered by [Google Gemini](https://ai.google.dev).