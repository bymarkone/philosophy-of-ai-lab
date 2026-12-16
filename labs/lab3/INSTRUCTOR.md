# Lab 3 — Instructor notes

Session 4, 15:30 to 17:00. Students in pairs on their own laptops, you project the same notebook. Same mechanics as Labs 1 and 2, except many cells now use Colab sliders and dropdowns (`#@param` forms) that re-run automatically when changed.

> Note: Parts A to F are live. These notes cover A to D; Part E (Pearl, 2019) and Part F (Landgrebe and Smith, 2026) were added after they were written and are not in the timing below.

## Timing

Four rich notebooks are tight for 90 minutes once setup cells and discussion are counted. Treat **Parts A, B and D** as the spine if the room moves slowly, or run **A → B → C → D** briskly with one discussion question per part.

| Time | Part | Notes |
|---|---|---|
| 15:30 | Index, 5 min | Open `00-index`. Point at the green lane on the timeline. Explain that moving a slider re-runs the cell, and everyone starts the setup cell in `01` while you talk. |
| 15:35 | A — What is out there?, 20 min | Commuter map, gallery (briefly), fog slider, Guess World 2 (hidden minority), 1-hump vs 2-hump vs 10-hump, invented commuters landing in the river. Skip Section 6 ("Try changing the city") if short on time; keep Section 7 (`after "the"`) as the bridge to B. |
| 15:55 | B — What comes next?, 20 min | Shannon's method, look-back slider next to his 1948 samples, writing film, word-by-word copying at 4 words back. Let pairs play 10–20 rounds of the guessing game (remind them to press **Play**). Finish on the entropy curve (grey vs red) and the gapped sentence read aloud. |
| 16:15 | C — Who decides what matters?, 25 min | Size table (9×9 full colour = 586 digits). 4 vs 6 line-up, then 5 minutes on the 3-measurement game. Let the network run (slider 1 to 16), show the race chart and `weigh_the_pixels()` caveat. Rashomon slider (warn about the ~20 s first run). Close on the doctor/scan dilemma. |
| 16:40 | D — Can we trust what it learned?, 20 min | 60 mushrooms, make the room commit to a bet *before* revealing the new mushrooms. Coin-flip wood (memoriser still 100%). 3 dots vs 4 dots (tie back to Lab 2's XOR). Gap chart. Finish on the modern-deep-learning question. |

If a pair falls behind, tell them to move to the next notebook with the room. Every notebook is independent once its setup cell has run.

## What to say at each part

**A.** The whole point is one picture: *a dataset is not the world, only a sample from it.* Pause on World 2 in the guessing game—with 10 people, the small minority group simply vanishes, with no clue in the data that it exists. Pause again on the 1-hump model dropping ~183 invented commuters into the river and ~37 before they leave home: a wrong model does not warn you, it just hallucinates plausible-looking numbers.

**B.** Entropy without formulas: "average yes/no questions per letter" is exact. The red-vs-grey curve in Section 6 is the first place overfitting appears as a plot (and ties Part A's 10-hump spikes to Part D's memoriser). Let pairs read the gapped sentence aloud to each other around 40–50% missing letters; they feel Shannon's 50% redundancy estimate directly. Note that *Die Verwandlung* is bundled for German—students can also paste their own text if it is at least 2,000 characters.

**C.** Do not skip the size table in Section 2: it explains *why* Part B's simple counting dies on images, forcing a choice of what to leave out. After Section 5, highlight both honest caveats built into the notebook: (1) plain logistic regression on raw pixels (`weigh_the_pixels()`, 98%) actually beats the hidden-layer network here, so the win comes from learning weights from data rather than magic depth; (2) "finding its own measurements" is our gloss, not Breiman's. Section 6's Rashomon slider sharpens the closing question: interpretability is harder to defend if interpretable models *also* tell ten different stories.

**D.** Under the hood, the three machines are linear logistic regression ("the straight line"), degree-2 polynomial logistic regression ("the bent line"), and 1-nearest neighbour ("the memoriser"). Make sure everyone locks in their bet in Section 2 before scrolling down. The coin-flip wood in Section 3 is the fastest way to make Vapnik click: a machine that can fit anything scores 100% on nonsense, so 100% proves nothing. If a sharp student asks *"what if I put 3 dots in a straight line?"*, give Vapnik's definition: VC dimension asks whether there exists *some* arrangement of $h$ points that can be shattered, not every arrangement.

## Where students get stuck

- **Colab shows an old version of a notebook after a push.** Open each changed notebook once with `?flush_cache=true` appended to its URL before class; after that the plain link is fresh.
- **"This notebook was not authored by Google."** Click **Run anyway**. Say it before they start.
- **`NameError` after dragging a slider.** Slider cells depend on the setup and import cells above them. Tell them: **Runtime → Run before** (or run from the top with `Shift+Enter`).
- **Part B Section 5 (guessing game) does not start when changing the controls.** By design, this cell does not auto-run because it waits for keyboard input. Click the **Play** button (or press `Shift+Enter`). To guess a space, just press Enter.
- **Part C Section 4: `my own measurement` raises an error.** They selected it before running the cell right above that defines `my_measurement`. Run that cell once, then pick it again.
- **Part C Section 6 seems frozen for ~20 seconds.** The first run trains all ten 8-hidden-unit networks (3,000 epochs each) to print the summary line. After that, results are cached and moving the slider is instant.
- **Part D Section 4: changing `dot_4` does nothing.** `how_many_dots` is still set to `3`. Switch it to `4` to use the fourth dot.
- **Part B `film_writing` does not play.** Wait a moment for the cell output to finish rendering, or use the step button.

## Numbers you may be asked for

| | |
|---|---|
| Part A: real commuters in the river (25–35 min) | 0.4% (about 4 in 1,000) |
| Part A: 1-hump model on 200 people | peak at 35 min; predicts ~20% in 25–35 min; 183 of 1,000 generated land in river, 37 negative |
| Part A: words after `"the"` in *Alice* | 1,643 occurrences, 451 distinct words (top: `"queen"`, 65) |
| Part B: symbols in *Alice* (Shannon's alphabet) | 27 (`a`–`z` and space) |
| Part B: unseen entropy (yes/no questions/letter) | look-back 0 → 4.1, 1 → 3.2, 4 → 1.9 (best), 8 → 2.3 |
| Part C: handwritten digits split | 1,797 total (8×8, 17 greys, 43 writers): 1,200 train, 597 new |
| Part C: full joint table, 8×8 B&W / 9×9 colour | 20-digit number (~1.8 × 10^19) / 586-digit number |
| Part C: 4 vs 6 (`top half` / `top right corner`) | 76% (cut at 7.0) / 88% |
| Part C: 0 vs 1 (`paper closed in by ink`) | 100% on new pictures |
| Part C: 4 vs 9 best single measurement | `ink in the bottom left corner`, 89.6% (shown as 90%) |
| Part C: all 10 digits (best 3 / all 12 by hand) | 58% / 83% |
| Part C: Lab 2's network (4 / 8 hidden units) | 89% / 96% (95%–97% across starts 1–10; 610 weights total for 8 units) |
| Part C: one weight per pixel, no hidden layer | 98% |
| Part D: mushrooms (seen / new / rule exceptions) | 60 / 2,000 / 12% (so best possible accuracy is 88%) |
| Part D: real wood (seen → new) | straight 80% → 77%; bent 87% → 83%; memoriser 100% → 75% |
| Part D: coin-flip wood (seen → new) | straight 57% → 52%; bent 62% → 51%; memoriser 100% → 49% |
| Part D: straight-line VC game (3 dots / 4 dots) | 8 of 8 / 14 of 16 (missing the 2 XOR colourings) |

## Running locally

```
.venv/bin/python -m tools.build_lab3            # rebuild notebooks from tools/lab3/*.py
.venv/bin/python tools/check_notebooks.py lab3  # execute every Lab 3 notebook, fail on error
.venv/bin/pytest                                # tests for the code behind the notebooks
```

The notebooks are generated. Edit the prose in `tools/lab3/part_*.py` and rebuild; do not edit the `.ipynb` files by hand.
