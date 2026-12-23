# Fighter picture kit

Makes the pictures on the fighter cards (`f/<slug>.webp`): cut out of the white background, slightly sharpened, and framed so
**every face is the same size and in the same place**. The owner asked for this on Dec 23 2026, because newly added fighters
(ESPN headshots, face filling the picture) looked zoomed in next to the others (upper-body photos).

## Standing rule: every new fighter goes through this kit
1. Save his headshot on a white background, 320x320, as `p/<slug>.webp`, as before. (The resume kit reads `p/`, so keep that file.)
2. Run `sh tools/photo-kit/make.sh <slug> [<slug> ...]` from the repo. The first run installs its models from PyPI and npm (about 2 minutes),
   then it takes a few seconds per fighter. It writes `f/<slug>.webp` and adds his measurements to `faces.json`.
3. In `const D` set `"pic": "f/<slug>.webp"` (not `p/`).
4. Look at his card next to a few others. If he still looks bigger, smaller or off-centre, add him to `adjust.json` as
   `"<slug>": [size, right, down]` (for example `[0.95, 0, 0.01]`) and run step 2 again.

## What the steps do
`upscale.py` 320 -> 1280 px, blended with a plain enlargement so nobody's face changes. No face-redrawing models, on purpose.
`matte.py` finds the outline. `cut.py` removes the white rim and keeps loose hair. `face.py` measures eyes, chin and face height.
`frame.py` applies the common size (`FH`), eye height (`EY`) and soft edges where the original photo ends at the shoulders.

An upper-body photo (UFC.com style) looks better than an ESPN headshot, because the shoulders are in the picture. Use one when the owner sends it.

## Where faces are shown
Cards use `f/` as it is. Lists, pick screens and games zoom `f/` pictures and ESPN headshots by different amounts so they match:
see "every face the same size everywhere" in the `lxcss` styles in `index.html`.

## Home film
`film/` holds the scripts that rebuilt the scroll film in `h/` from the old frames (Dec 23 2026): the old clip had 73 different frames, each
saved twice, at 960x540 on phones. They were cleaned and sharpened, a captured mouse cursor was removed, and a true in-between frame was added
between every two. `h/m` is portrait for phones and follows the fighter, `h/d` is for wide screens. Even numbers are real frames.
