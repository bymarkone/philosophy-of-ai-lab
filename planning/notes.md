# Notes

## Decisions taken with the instructor (20.10.2026)

- Five labs = Sessions 2 to 6. Session 1 has no lab. Lab 5 content stays open until the Session 1 vote.
- Students know how to code, few are programmers. Insight over code.
- Google Colab, repository on GitHub (handle `bymarkone`).
- numpy for labs 1 to 3, PyTorch for lab 4, scikit-learn allowed in lab 3.
- Chess: python-chess for rules only; minimax and evaluation are ours and visible. Depth 3 is slow on purpose.
- Lab 1 core is Parts A, B, E. D is the first extension, C the second.
- Expert systems folded into Part D as the rule-counting exercise. No separate rule engine.
- One short notebook per part plus an index notebook.
- Students in pairs on their own laptops, instructor projects the same notebook.
- Transformer corpus (lab 4): maybe a small Wittgenstein-style language game. Decide later.
- Dataset for labs 3 and 5: decide when we get there.

## Decisions taken with the instructor (03.11.2026), Lab 2

- Five parts: A McCulloch-Pitts, B perceptron with every parameter changeable, C Minsky and Papert, D hidden layer and backprop, E "what did it learn?" (the planted dot and the Fodor-Pylyshyn swap test).
- Backprop stays on XOR, the letters and the 1986 mirror example, numpy only. The deep network on a shared dataset belongs to Lab 3 (Session 4).
- No ipywidgets sliders: "change these numbers and run" plus films with a step button, as in Lab 1.
- Lab 1 Part E was reworked on 01.11.2026: addition (tally marks, then decimal by counting on fingers) replaced the a^n b^n checker and the binary increment, which students found hard to follow.

## Decisions taken with the instructor (16.12.2026), Lab 3

- The lab is "Learning from data": the statistical frame, with Lab 2's network running through it. The papers' points matter, but they come at the end of each part, not as the frame.
- Five parts, in this order: A the world as a distribution, B Shannon, C Breiman, D Vapnik, E Pearl.
- The students are not very technical and want more to play with. So: sliders (Colab `#@param` forms that re-run the cell; this replaces Lab 2's "no sliders" rule for this lab), one game per part, plain language, and it should be fun.
- Part A starts with a world you can see and shows that distributions are everywhere (letters, words, pixels) before anything is hidden.
- Language and images are used wherever they serve best. Breiman uses images to show a network finding its own representations.
- English text: *Alice's Adventures in Wonderland* (public domain, Project Gutenberg), bundled in the package. German text: Kafka, *Die Verwandlung* (public domain, Project Gutenberg), proposed by Claude and not yet confirmed by the instructor.
- Pictures should show people as people and be very intuitive: Part A draws figures on a city map, not dots on an axis.
- Digits: the 8 by 8 set that ships with scikit-learn. scikit-learn is now a dependency.

## Assumptions

- Colab runs Python 3.12 with numpy and matplotlib preinstalled; python-chess is pip-installed by the first cell.
- Depth 3 chess search in pure Python on Colab takes seconds, depth 4 takes a minute or more. This is part of the lesson.

## Corrections made while reading the papers

- Missionaries and cannibals is not in McCarthy and Hayes 1969. The paper uses the monkey and bananas problem and the telephone example. Part D uses monkey and bananas.

## Open questions

- Which GitHub repository name? Was assumed `bymarkone/seminar-laboratory`; the user pushed to `bymarkone/philosophy-of-ai-lab` on 28.10.2026 and links were updated.
- Lab 5 content.
- 28.10.2026: one entry link per lab. The index notebook links each part on Colab; students get only the index URL. Notebook cell ids are deterministic so rebuilds only diff edited cells.
