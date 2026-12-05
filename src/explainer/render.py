import subprocess
from datetime import datetime
import shutil
from pathlib import Path

VIDEOS_DIR = Path("videos")

def render(code):


    with open("scene.py", "w", encoding="utf-8") as f:
        f.write(code)

    result = subprocess.run(["manim", "-qh", "scene.py", "ExplainScene"], capture_output=True, text=True)

    if result.returncode != 0:
        return False, (result.stdout + result.stderr)[-2000:]

    rendered = Path("media/videos/scene/1080p60/ExplainScene.mp4")

    VIDEOS_DIR.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    saved = VIDEOS_DIR / f"explain_{stamp}.mp4"
    shutil.copy(rendered, saved)

    return True, str(saved)