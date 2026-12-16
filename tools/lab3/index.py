from tools.nb import colab, md, raw

TITLE = "Lab 3 — Learning from data"

# (letter, title, file or None if the part is not out yet, what you will see)
PARTS = (
    ("A", "What is out there?", "01-what-is-out-there.ipynb",
     "The core idea behind all four papers. We build a small synthetic city so you can see its full distribution, "
     "then hide the map and try to recover it from a sample, seeing how a poor model invents commuters living in the river."),
    ("B", "What comes next?", "02-what-comes-next.ipynb",
     "Shannon, 1948. A simple letter-counting model reads *Alice in Wonderland* and generates fake English. "
     "You adjust how far back it looks, try your own text, and compete against it at predicting the next letter."),
    ("C", "Who decides what matters?", "03-who-decides-what-matters.ipynb",
     "Breiman, 2001. Handwritten digits classified in two ways: first using features you choose yourself for a simple model, "
     "then feeding raw pixels straight into Lab 2's neural network, which gets higher accuracy without being able to explain its rules."),
    ("D", "Can we trust what it learned?", "04-can-we-trust-it.ipynb",
     "Vapnik, 1999. Three machines learn to tell poisonous mushrooms from edible ones, and you bet on one before the new mushrooms arrive. "
     "The machine that scores perfectly on its own examples turns out the worst, and a game with three dots against four shows how to count what a machine is able to fit."),
    ("E", "What can data never tell it?", "05-what-data-cannot-tell.ipynb",
     "Pearl, 2019. Two hospitals keep exactly the same records of a drug that harms in one and helps in the other. "
     "You decide what to do from the records, then toss a coin to find out, and draw the causal diagram that tells the two apart."),
    ("F", "What if the world does not hold still?", "06-what-if-the-world-changes.ipynb",
     "Landgrebe and Smith, 2026. The objection to everything before it. A gamble in which the average player gets rich and almost every player goes broke, "
     "Part D's mushroom machines after the wood has changed, and a test that ends up rewarding the machine that learned by heart."),
)


def _row(letter: str, title: str, file: str | None, what: str) -> str:
    name = f"[{title}]({colab('labs/lab3/' + file)})" if file else f"{title} *(not out yet)*"
    return f"| {letter} | {name} | {what} |"


def cells():
    rows = "\n".join(_row(*part) for part in PARTS)
    return [md(f"""
# {TITLE}

Session 4 · Statistical AI

In Lab 2 we focused on how a neural network learns from examples. In this lab we shift focus to the data itself: where those examples come from, how much a system can infer from them, and what remains out of reach no matter how much data you collect.

The four papers in today's session approach this from different angles, all starting from the same basic picture: some process in the world generates observations, and a learning system only ever sees a sample of them. Part A introduces that framework, and Parts B through E each let you experiment directly with the central idea of one paper.

## What is in this lab

| Part | Notebook | What you will see |
|---|---|---|
{rows}

Click any available part to open it in Colab. It helps to work through them in order, since each notebook builds on concepts and examples from the earlier ones.

## How to use these notebooks

- Each notebook begins with a setup cell that fetches the lab code. Run that cell first (it usually takes 10 to 30 seconds).
- The first time you run a notebook, Colab will warn that it wasn't authored by Google. Click **Run anyway**; all the code is public on GitHub.
- Work through the cells from top to bottom by clicking a cell and pressing **Shift+Enter**.
- Many cells in this lab use **sliders and dropdown menus**. Changing a control re-runs the cell automatically; the underlying code is folded away, so double-click the cell if you'd like to inspect it.
- Slider cells depend on the cells above them having been run first. If you hit a `NameError`, run the notebook again from the top.
- Feel free to experiment whenever a notebook suggests tweaking a parameter or editing a line of code. You can't break anything permanently, and if things get tangled up you can simply reload the page and start over.

## The thread

![A short history of AI]({raw("labs/lab1/img/timeline.png")})

The green lane. Parts A to E circle around one problem: a system has a sample of data and tries to learn something about the world that produced it.

- **Part A** introduces the idea of a **distribution**, capturing which outcomes are common and which are rare.
- **Part B** tests how far simple frequency counting can go. Shannon's model generates surprisingly plausible English from counts alone, right up until it starts memorising the book.
- **Part C** shows where plain counting runs out of steam. Even for tiny digit images, there are far too many possible pixel combinations to count directly, so someone has to decide which features matter. Breiman's two cultures capture the choice between having a human pick those features or letting the model learn them itself.
- **Part D** (Vapnik) asks when a model's performance on training data actually carries over to unseen cases.
- **Part E** (Pearl) looks at questions that no amount of observational data can settle on its own.
- **Part F** (Landgrebe and Smith) is the objection: all of this assumes a world that holds still, and the world that matters may not.

## Papers

- Shannon, C. E. (1948). A Mathematical Theory of Communication. *Bell System Technical Journal* 27, 379–423 and 623–656.
- Breiman, L. (2001). Statistical Modeling: The Two Cultures. *Statistical Science* 16(3), 199–215.
- Vapnik, V. N. (1999). An Overview of Statistical Learning Theory. *IEEE Transactions on Neural Networks* 10(5), 988–999.
- Pearl, J. (2019). The Seven Tools of Causal Inference. *Communications of the ACM* 62(3), 54–60.
- Landgrebe, J. and Smith, B. (2026). Why machines will still not rule the world. arXiv:2610.11424.

All quotes in the notebooks are taken verbatim from these papers.

The texts used in Part B are *Alice's Adventures in Wonderland* by Lewis Carroll and *Die Verwandlung* by Franz Kafka (both public domain, via Project Gutenberg). The handwritten digits in Part C come from scikit-learn. The mushrooms in Part D and the hospitals in Part E are made up.
""")]
