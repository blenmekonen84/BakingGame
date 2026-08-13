# 112 Cakery — Bakery Game

A small baking game built with the CMU Graphics library (originally created in the CS Academy / CMU Graphics sandbox).

Features
- Choose batter flavors, pour into pan, bake layers, add frosting and toppings, and serve customers.
- Scoring and simple progression.

Running locally
1. Install Python 3.10+.
2. Install the CMU Graphics package:

```bash
pip install cmu-graphics
```

3. Run the game:

```bash
python bakery.py
```

About GitHub Pages
- GitHub Pages serves static sites (HTML/CSS/JS). This project is a Python app and cannot run directly on GitHub Pages.
- I added a small static landing page in the `docs/` folder so you can publish a project page with instructions and a link to the repository files.

To publish the landing page via GitHub Pages:
1. On GitHub, go to the repository Settings → Pages.
2. Under "Source", select the `main` branch and the `/docs` folder (or choose the `gh-pages` branch if you prefer).
3. Save. GitHub will provide a site URL (e.g., `https://<your-username>.github.io/<repo-name>/`).

If you want a runnable web demo, we can:
- Convert the game to a browser-friendly JS version, or
- Deploy a small VM/container that runs the Python app and exposes it over the web.

Credits
- Original code from CMU Graphics / CS Academy sandbox; images and audio referenced in the code are loaded from external CMU-hosted URLs.

If you want, I can enable the Pages site by creating the `docs/` index and pushing (done below), and then guide you through the GitHub Settings step or check the published URL once Pages builds.