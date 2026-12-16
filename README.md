# Philosophy of AI — Laboratories

Hands-on laboratories for the seminar *Philosophy of Artificial Intelligence*, TUM, Winter Semester 2026/27.

Each lab is a few short notebooks. Open them in Google Colab, press run, read, change something, see what happens. You do not need to install anything.

## Lab 1 — Search, symbols, machines (Session 2)

| | Notebook | Open |
|---|---|---|
| 0 | Index: what this lab is | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab1/00-index.ipynb) |
| A | How big is the game? | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab1/01-how-big-is-the-game.ipynb) |
| B | One search, three games | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab1/02-one-search-three-games.ipynb) |
| C | Recognising a letter, 1961 style | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab1/03-recognising-a-letter.ipynb) |
| D | Planning and the frame problem | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab1/04-planning-and-the-frame-problem.ipynb) |
| E | A Turing machine next to an automaton | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab1/05-turing-machine-and-automaton.ipynb) |

## Lab 2 — Neurons, the perceptron, and what it learned (Session 3)

| | Notebook | Open |
|---|---|---|
| 0 | Index: what this lab is | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab2/00-index.ipynb) |
| A | Neurons as logic | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab2/01-neurons-as-logic.ipynb) |
| B | The perceptron | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab2/02-the-perceptron.ipynb) |
| C | Breaking it | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab2/03-breaking-the-perceptron.ipynb) |
| D | A hidden layer | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab2/04-a-hidden-layer.ipynb) |
| E | What did it learn? | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab2/05-what-did-it-learn.ipynb) |

## Lab 3 — Learning from data (Session 4)

| | Notebook | Open |
|---|---|---|
| 0 | Index: what this lab is | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab3/00-index.ipynb) |
| A | What is out there? | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab3/01-what-is-out-there.ipynb) |
| B | What comes next? | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab3/02-what-comes-next.ipynb) |
| C | Who decides what matters? | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab3/03-who-decides-what-matters.ipynb) |
| D | Can we trust what it learned? | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab3/04-can-we-trust-it.ipynb) |
| E | What can data never tell it? | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab3/05-what-data-cannot-tell.ipynb) |
| F | What if the world does not hold still? | [Colab](https://colab.research.google.com/github/bymarkone/philosophy-of-ai-lab/blob/main/labs/lab3/06-what-if-the-world-changes.ipynb) |

Labs 4 and 5 follow, one per session.

## Running locally

```
uv venv --python 3.12 .venv
uv pip install -p .venv/bin/python -e ".[dev]"
.venv/bin/pytest
.venv/bin/jupyter lab labs/
```
