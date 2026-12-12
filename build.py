import os
import shutil
from app import add


def build():
    dist_dir = "dist"
    os.makedirs(dist_dir, exist_ok=True)

    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    sample_sum = add(10, 20)
    html = html.replace("Sample sum (10 + 20) = 40", f"Sample sum (10 + 20) = {sample_sum}")

    with open(os.path.join(dist_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)

    shutil.copy2("app.py", os.path.join(dist_dir, "app.py"))
    print("Build completed successfully -> dist/index.html")


if __name__ == "__main__":
    build()
