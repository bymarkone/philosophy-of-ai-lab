# M3 — Lab 3: Learning from data

> Status: IN PROGRESS
> Index: [../PLAN.md](../PLAN.md)

Session 4, Statistical AI. Papers: Shannon 1948, Breiman 2001, Vapnik 1999, Pearl 2019, and Landgrebe and Smith 2026 as the objection. Readings: Dreyfus chapter 4, Cristianini chapters 7 and 8. Lab slot 15:30 to 17:00.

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
Why: a text is a distribution too, and predicting the next letter is what a language model does. Built, waiting for the instructor's check.
- [x] T3.2.1 Shannon's by-hand method written in the notebook in full; the machine with look-back 0 to 10, Shannon's own 1948 samples beside it.
- [x] T3.2.2 What the machine expects next as bars for any typed letters; a film of it writing one letter at a time.
- [x] T3.2.3 Word by word, with the share copied from the book: at four words back it recites.
- [x] T3.2.4 Another text: Kafka's *Die Verwandlung* bundled as the German book, or a pasted text (under 2,000 characters: say so, use the book).
- [x] T3.2.5 Game: guess the next letter against the machine, 20 letters, on sentences that are not in the book.
- [x] T3.2.6 Surprise as yes/no questions per letter, on read and on unseen text; letters taken out of a sentence (Shannon's own test); the 50% quote.
- [x] T3.2.7 Ending: meaning set aside (the paper's introduction), the bridge to Lab 4, the question for the room.
- [x] T3.2.8 Tests: the machine, the surprise curve, copying, the game, the text chooser.

## E3.3 — Part C: Who decides what matters? (Breiman)
Why: the two cultures, shown as hand-made measurements of a digit against a network that finds its own.
Status: IN REVIEW (built and checked locally; waiting for the instructor's read and a run on Colab).
- [x] T3.3.1 Hand-made measurements of a digit, with a way to add one's own (`measures.py`)
- [x] T3.3.2 The two learners, scored on pictures kept aside: weighed measurements, and Lab 2's network on raw pixels (`cultures.py`)
- [x] T3.3.3 Pictures: digits lined up along a measurement, maps of two measurements, hidden units with their favourite pictures, both sides against the number of numbers (`digitplots.py`)
- [x] T3.3.4 Game: pick three measurements against a network with three hidden units; the ten best sets of three
- [x] T3.3.5 Rashomon: another start gives other hidden units and the same score
- [x] T3.3.6 Notebook says that "finding its own measurements" is our reading, and that one weight per pixel does as well without a hidden layer
- [x] T3.3.7 Breiman quotes checked against the PDF (abstract, sections 8, 9.4, 11)
- [x] T3.3.8 Tests: measurements, the split, the rule, both learners
- [x] T3.3.9 Section 2: the digit as a chain of conditional chances, pixel by pixel; the full table needs 2^64 - 1 numbers; made-up digits that turn into copies (`pixelchain.py`)
- [x] T3.3.10 One line of the chain drawn on a picture: the pixel asked about, the pixels it is given, and how many pictures still agree (`chainplots.py`)
- [x] T3.3.11 The whole table for a picture shrunk to 3 by 3: all 512 possible pictures with the count of ours under each, as a static picture (`chainplots.py`)
- [x] T3.3.12 Static table of the numbers the full table needs for other pictures, 3 by 3 to 64 by 64, black and white to full colour, each row with a sample picture (`tools/lab3/samples.py` writes them to `labs/lab3/img`)
- [x] T3.3.13 Section 2 cut down: the printed first lines of the table, the pixel-by-pixel walk-through and the 2^64 cell are gone; the chain view leads straight to the table of sizes
- [x] T3.3.14 Notebook shortened: the 3 by 3 sheet and the machine that draws made-up digits are out of section 2 (their code stays in `chainplots.py`, `digitplots.py` and `pixelchain.py`, unused by the notebook)
- [x] T3.3.15 Section 3 rewritten in plainer steps around 4 against 6: the idea, the number (ink in the top half), the line-up, the one cut; then a sharper idea (top right corner)
- [x] T3.3.16 Section 6 ("Open the box") removed; "Train it again" is section 6 now, cut down to the slider, two observations and one Breiman quote

## E3.4 — Part D: Can we trust what it learned? (Vapnik)
Why: a perfect score on the examples says nothing by itself.
Status: IN REVIEW (built and checked locally; waiting for the instructor's read and a run on Colab).
- [x] T3.4.1 A made-up wood: mushrooms as cap width and stem height, a hidden rule, one in eight breaks it; three machines, straight line, bent line, memoriser (`trust.py`)
- [x] T3.4.2 Game: place your bet on one of the three before the new mushrooms are shown; the memoriser, perfect on its own mushrooms, is the worst
- [x] T3.4.3 A wood with no rule (a coin decides): the memoriser still scores 100% on what it saw
- [x] T3.4.4 Game: three dots against four. The straight line does all 8 colourings of 3 dots and 14 of 16 of 4 dots (Lab 2's XOR); the VC dimension
- [x] T3.4.5 Capacity against examples: the gap between seen and new closes for the two lines and never for the memoriser
- [x] T3.4.6 Pictures: the three machines' maps with mushrooms, the gap, the dot game (`trustplots.py`)
- [x] T3.4.7 Vapnik quotes checked against the PDF pages (sections III-B, V-E, VI)
- [x] T3.4.8 Tests: the wood, the three machines, the coin, the gap, the dot count, the bet
- [x] T3.4.9 Linked from the index notebook and the README
- [x] T3.4.11 The ERM principle explained in section 1: risk (the whole wood), empirical risk (the basket), and Vapnik's statement of the principle (section I-D, checked against the PDF page)
- [ ] T3.4.10 Check the menus on Colab itself

## E3.5 — Part E: What can data never tell it? (Pearl)
Why: seeing is not doing.
Status: IN REVIEW (built and checked locally; waiting for the instructor's read and a run on Colab).
- [x] T3.5.1 A made-up hospital worked out exactly from a few shares: severity, the doctors' habit, who recovers (`causes.py`)
- [x] T3.5.2 Two worlds with the same data: the North (drug harms) and the South (drug helps, given mostly to the severe) keep identical records
- [x] T3.5.3 Doing: a coin gives the drug and the two hospitals come apart
- [x] T3.5.4 The drug story with one dial for the doctors' habit: the records move, the drug does not
- [x] T3.5.5 Game of five hospitals built and then taken out of the notebook to keep it short (its code stays in `causes.py`, unused)
- [x] T3.5.6 Pearl's ladder as a table, with the counterfactual as the third level
- [x] T3.5.7 Pictures: patients as figures in two groups, split by severity; the dial; the game's bars (`causeplots.py`)
- [x] T3.5.8 Pearl quotes checked against the page image (CACM version, section "The Three-Level Causal Hierarchy" and its footnote b)
- [x] T3.5.9 Tests: the same records, the experiment, the dial, the game
- [x] T3.5.10 Linked from the index notebook and the README
- [x] T3.5.12 Causal diagrams of the two hospitals: the South has one arrow more, from the illness to the drug; with a coin that arrow is cut (`causes.arrows`, `causeplots.draw_diagrams`)
- [x] T3.5.13 The diagram comes first with two boxes (what the records suggest) and is updated when the illness is brought in
- [x] T3.5.14 Doing without the coin: the do notation and the adjustment by hand in one cell (65% and 55% from the South's records with the illness written in); a third line on the dial (`Hospital.adjusted`)
- [x] T3.5.15 Section 3, Imagining: four kinds of patient with two futures each, a slider for how many the drug harms; the experiment stays the same while the answer for one patient runs from 0% to 100% (`causes.fates`, `draw_fates`)
- [x] T3.5.16 Why the South is 65% under the coin: a small table of who got the drug, and a sentence that doing concerns the next patients, not the past
- [ ] T3.5.11 Check the menus and sliders on Colab itself
- Not built: the plan's "break the machine (find the dot)" on pictures. A dot planted on the 9s did not fool the network on 4 against 9 (it flipped 2 to 5% of 4s), and Lab 2 Part E already has the dot; section 4 refers back to it.

## E3.6 — Index, instructor notes, verification
Status: IN PROGRESS.
- [x] T3.6.1 Index notebook `00-index.ipynb`: the five parts (D and E listed without a link until they exist), how sliders work, the thread, the papers
- [x] T3.6.2 README links for Lab 3 (index and parts A to C)
- [x] T3.6.3 Link parts D and E from the index and the README once built (set their file in `tools/lab3/index.py`)
- [x] T3.6.4 INSTRUCTOR.md
- [ ] T3.6.5 All notebooks execute, pytest green, sliders checked on Colab

## E3.7 — Part F: What if the world does not hold still? (Landgrebe and Smith)
Status: IN REVIEW. The objection to Parts A to E, as Dreyfus is to Labs 1 and 2. Value: students see the limits argued from inside the statistical frame, with the machines they already know. Language-model benchmarks are left for the lab on language.
- [x] T3.7.1 `seminarlab/lab3/limits.py`: the gamble worked out exactly (`after`, `players`), the wood with its rule moved (`later_mushrooms`, `scores_later`), the leaked test (`scores_on_test`, `winner`); tests in `tests/test_lab3_limits.py`
- [x] T3.7.2 `seminarlab/lab3/limitplots.py`: `draw_gamble`, `draw_wood_later`, `draw_drift`, `draw_leak`
- [x] T3.7.3 Notebook `06-what-if-the-world-changes.ipynb` (`tools/lab3/part_f.py`): the objection, the gamble, the wood changes (slider), the test leaks (slider), what it shows and does not, other voices, for the room. Quotes checked against the PDF text (arXiv:2610.11424)
- [x] T3.7.4 Other voices, a line each, no language-model sources: Cantwell Smith 2019, Fjelland 2020, Marcus 2018, Mitchell 2021, Chollet 2019, van Rooij et al. 2024
- [x] T3.7.5 Linked from the index notebook and the README; instructor note says F is not in the timing
- [ ] T3.7.6 Check the two sliders on Colab itself
