# M3 — Lab 3: Learning from data

> Status: IN PROGRESS
> Index: [../PLAN.md](../PLAN.md)

Session 4, Statistical AI. Papers: Shannon 1948, Breiman 2001, Vapnik 1999, Pearl 2019. Readings: Dreyfus chapter 4, Cristianini chapters 7 and 8. Lab slot 15:30 to 17:00.

The lab is about learning from data: the statistical frame, with Lab 2's network as the running character. The papers speak at the end of each part, as the quote and the question. Each part answers one plain question and has one game.

**Acceptance.** Every notebook runs top to bottom on Colab with no setup. The students are not technical: one story, one picture and at most two sliders per step; plain names for every dial; pictures before numbers. Each part has something to play with (sliders that re-run the cell) and ends on a verbatim quote and a question for the room.

## E3.0 — Library and delivery
Why: the same Colab delivery as Labs 1 and 2, plus sliders.
- [x] T3.0.1 `seminarlab/lab3` package; scikit-learn added as a dependency (digits); *Alice's Adventures in Wonderland* bundled as package data.
- [x] T3.0.2 `form()` cell helper in `tools/nb.py`: Colab `#@param` sliders and menus, code folded away, plain cell elsewhere.
- [x] T3.0.3 Build script `tools/build_lab3.py`; notebooks execute under `tools/check_notebooks.py`.
- [ ] T3.0.4 Check the slider cells on Colab itself once the branch is pushed (forms cannot be tested locally).

## E3.1 — Part A: What is out there? (the distribution)
Why: the one idea the four papers share. The world produces examples, some often and some rarely; learning is guessing that pattern from a handful. Built, waiting for the instructor's check.
- [x] T3.1.1 A world you can see: commute times as a recipe and as a shaded shape, two humps and a valley.
- [x] T3.1.2 Gallery of real distributions in three rooms, all shown at once: language (letters, word lengths, word frequencies), images (the colours of a photograph, pixel darkness, where the ink of a 7 falls), medicine and chemistry (blood pressure, tumours, molecules in wine).
- [x] T3.1.3 Hide it: ask people (two sliders); the guess-the-world game with five hidden worlds.
- [x] T3.1.4 Fit humps to the dots: one hump in the valley, two humps right, ten humps on twenty people.
- [x] T3.1.5 Make new people from the model; the one-hump model invents commuters who do not exist.
- [x] T3.1.6 Change the world (cyclists), the next-word distribution as the bridge to Part B, Breiman's black box and the question for the room.
- [x] T3.1.7 Tests: worlds, hump fitting, text counts, digits.
- [x] T3.1.8 People as people: every person is a small figure. The crowd stands in columns by commute time; under it a city map in minutes (Old Town, the river, Hillside, the railway), in fog when the city is hidden. Invented people land in the river.
- [x] T3.1.9 Each hump of the model drawn by itself, with a marker at its middle; prose on why extra humps crowd into the same two neighbourhoods.

## E3.2 — Part B: What comes next? (Shannon)
Why: a text is a distribution too, and predicting the next letter is what a language model does.
Outline agreed on 16.12.2026:
- Letters by frequency; then the machine looks back 0 to 5 letters, then whole words. Shannon's own 1948 samples next to ours.
- Source dial: English book, German book, or pasted text (too short: say so and use the book). Long look-back on a short text copies the source.
- Game: you against the machine, guessing the next letter, scoreboard over 20 letters.
- Surprise told as yes/no questions per letter; a sentence without vowels.
- Bridge to Lab 4. Closing quote: Shannon on meaning being irrelevant to the engineering problem.
- Open: the German text (proposed: Kafka, *Die Verwandlung*).

## E3.3 — Part C: Who decides what matters? (Breiman)
Why: the two cultures, shown as hand-made measurements of a digit against a network that finds its own.
- Game: beat the network with two or three hand-made measurements. Then draw what the hidden units found.
- Rashomon: train again, different hidden pictures, same score.
- Say in the notebook that "learning representations" is our reading, not Breiman's wording.

## E3.4 — Part D: Can we trust what it learned? (Vapnik)
Why: a perfect score on the examples says nothing by itself.
- Game: place your bet on three machines, stiff to very flexible, before the new pictures are shown.
- The memoriser; shuffled labels; the 3-points-against-4 game (Lab 2's XOR as capacity).

## E3.5 — Part E: What can data never tell it? (Pearl)
Why: seeing is not doing.
- Game: break the machine (find the dot). Seeing against doing on pictures.
- The drug story with one dial for the confounder; two worlds with the same data.

## E3.6 — Index, instructor notes, verification
- Index notebook, INSTRUCTOR.md, README links, all notebooks execute, pytest green.
