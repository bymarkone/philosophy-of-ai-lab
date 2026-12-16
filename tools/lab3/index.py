from tools.nb import colab, md

TITLE = "Lab 3 — Learning from data"

# (letter, title, file or None if the part is not out yet, what you will see)
PARTS = (
    ("A", "What is out there?", "01-what-is-out-there.ipynb",
     "The idea all four papers start from. A small city you can see whole, then only through the people you ask. "
     "You guess its shape from a handful of them, and a wrong guess invents commuters who live in the river."),
    ("B", "What comes next?", "02-what-comes-next.ipynb",
     "Shannon, 1948. A machine reads *Alice in Wonderland*, counts which letter follows which, and writes fake English. "
     "You set how far back it looks, feed it your own text, and play against it at guessing the next letter."),
    ("C", "Who decides what matters?", "03-who-decides-what-matters.ipynb",
     "Breiman, 2001. Handwritten digits, read two ways. You pick what to measure in a picture and a simple model weighs it. "
     "Then Lab 2's network gets the raw pixels and picks for itself. It wins, and cannot say why."),
    ("D", "Can we trust what it learned?", None,
     "Vapnik, 1999. A machine that scores perfectly on the pictures it learned from, and what that score is worth on new ones."),
    ("E", "What can data never tell it?", None,
     "Pearl, 2019. Two worlds that produce the same data, and the difference between seeing something and doing it."),
)


def _row(letter: str, title: str, file: str | None, what: str) -> str:
    name = f"[{title}]({colab('labs/lab3/' + file)})" if file else f"{title} *(not out yet)*"
    return f"| {letter} | {name} | {what} |"


def cells():
    rows = "\n".join(_row(*part) for part in PARTS)
    return [md(f"""
# {TITLE}

Session 4 · Statistical AI

In Lab 2 a network learned from examples, and we looked at the network. This afternoon we look at the examples. Where do they come from? How much can a machine get out of them? And what can it never get out of them, however many there are?

The four papers of this session give four answers, and they share one starting point: somewhere out there is a process that produces the data, and a learner sees only a sample of it. Part A sets that picture up. Parts B to E each take one paper and let you run its idea.

## What is in this lab

| Part | Notebook | What you will see |
|---|---|---|
{rows}

Click a part to open it in Colab. Do them in order: each one uses a word or a picture from the one before.

## How to use these notebooks

- Each notebook starts with a cell that fetches the code. Run it first. It takes 10 to 30 seconds.
- The first time, Colab warns that the notebook was not authored by Google. Click **Run anyway**. The code is in the open on GitHub.
- Run cells from top to bottom. Click a cell and press **Shift+Enter**.
- New in this lab: many cells have **sliders and menus**. Move one and the cell runs again by itself. The code is folded away; double-click the cell if you want to read it.
- A slider cell needs the cells above it to have run. If you see a `NameError`, run the notebook from the top.
- Boxes marked **Try this** ask you to change something and look again. That is the point of the lab. Nothing you do can break anything. If you get lost, reload the page and start again.

## The thread

One question runs through all five parts: a machine has a sample, and wants to know the world the sample came from.

- **A** asks what that world is, and calls it a distribution: what is common and what is rare.
- **B** shows how far plain counting goes. Shannon's machine writes passable English from counts alone, and learns its book by heart when it counts too much.
- **C** shows why counting stops. The full table for one small picture has more lines than there will ever be pictures, so somebody has to decide what to leave out. Breiman's two cultures are two ways of deciding: a person does, or the machine does.
- **D** asks when the machine's decision can be trusted on cases it has not seen. That is Vapnik's question.
- **E** asks what no amount of data settles. That is Pearl's.

## Papers

- Shannon, C. E. (1948). A Mathematical Theory of Communication. *Bell System Technical Journal* 27, 379–423 and 623–656.
- Breiman, L. (2001). Statistical Modeling: The Two Cultures. *Statistical Science* 16(3), 199–215.
- Vapnik, V. N. (1999). An Overview of Statistical Learning Theory. *IEEE Transactions on Neural Networks* 10(5), 988–999.
- Pearl, J. (2019). The Seven Tools of Causal Inference. *Communications of the ACM* 62(3), 54–60.

Quotes in the notebooks are verbatim from these papers.

The texts the machine reads in Part B are *Alice's Adventures in Wonderland* by Lewis Carroll and *Die Verwandlung* by Franz Kafka, both in the public domain, from Project Gutenberg. The handwritten digits in Part C come with scikit-learn.
""")]
