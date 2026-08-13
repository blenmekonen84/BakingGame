# 112 Cakery — Bakery Game

A small baking game built with the CMU Graphics library (originally created in the CS Academy / CMU Graphics sandbox).

## Features
- Choose batter flavors, pour into a pan, and bake layers.
- Add frosting and toppings before serving each customer.
- Earn coins based on how closely the cake matches the recipe.
- Includes music and character art from CMU-hosted asset URLs.

## How to play
1. Click the start button and read the recipe.
2. Pick a batter flavor and pour it into the pan.
3. Put the cake in the oven until the progress bar fills.
4. Add the correct frosting and topping.
5. Serve the cake and collect coins.

## Controls
- Mouse click: select ingredients, buttons, and screens
- Click the oven and topping buttons to move between stages
- Press `C` on the topping screen for a quick auto-match shortcut

## Demo / video

Add your gameplay video by placing the file in an `assets/` folder and then using the embed below.

```html
<video width="800" controls>
  <source src="assets/gameplay-demo.mp4" type="video/mp4">
  Your browser does not support the video tag.
</video>
```

Example link format for a local video:

```markdown
[Gameplay demo](assets/gameplay-demo.mp4)
```

If you want to use a hosted video instead, use:

```markdown
[Gameplay demo](https://www.youtube.com/watch?v=YOUR_VIDEO_ID)
```

> Put your actual video file in `assets/` and replace `gameplay-demo.mp4` with the real filename.

## Running locally
1. Install Python 3.10+.
2. Install the CMU Graphics package:

```bash
pip install cmu-graphics
```

3. Run the game:

```bash
python bakery.py
```

## GitHub Pages
This project is a desktop Python app, so it does not run directly in GitHub Pages. The landing page in the `docs/` folder is only a static project page and instructions page.

## Notes
- The game relies on CMU-hosted audio/image assets referenced in the code.
- If you want a browser-playable version, the project would need to be rebuilt in HTML/JavaScript or wrapped in a web-compatible runtime.