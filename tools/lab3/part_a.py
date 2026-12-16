from tools.nb import code, form, md, setup


def cells():
    return [
md("""
# Part A — What is out there?

In Lab 2, our neural network learned from examples, without us ever stopping to ask where those examples came from.

All four papers in today's session share the same starting point: there is some process out in the world generating observations, where certain outcomes happen frequently and others rarely. In statistics, that underlying pattern of what is common and what is rare is called a **distribution**. Learning from data means trying to figure out that distribution from whatever sample of examples you happen to have.

This notebook doesn't belong to a specific paper from the syllabus. Instead, it introduces the main idea that the next four notebooks build on. We'll create a small synthetic world so we can see its distribution directly, then hide it and try to reconstruct it from a sample.

A quick note on the interface: several cells below have **sliders**. Moving a slider re-runs the cell automatically. If you want to look at the code behind any slider cell, double-click it.
"""),
setup(),
md("""
## 1. A world you can see

Imagine a small city where everyone commutes to the same workplace. About 40% of the residents live nearby and walk, taking around 12 minutes. The other 60% live farther out and take the train, which takes around 50 minutes.

The cell below turns that setup into a short Python function. It's the only piece of code in this notebook you actually need to read.
"""),
code("""
import numpy as np
rng = np.random.default_rng(1)

def one_commuter():
    if rng.random() < 0.4:              # 4 in 10 walk
        return rng.normal(12, 3)        # about 12 minutes, give or take 3
    return rng.normal(50, 6)            # the rest take the train: about 50, give or take 6

fifteen = [one_commuter() for _ in range(15)]
print([round(minutes) for minutes in fifteen])
"""),
md("""
That gives us fifteen commute times as a list of numbers, which is a bit dry to look at. Let's plot the same fifteen commuters instead.

In the figure below, the **map** at the bottom lays the city out by travel time rather than kilometres: the further right someone lives, the longer their commute. Old Town is close to work (walking distance), while Hillside sits across the river along the train line. Each figure on the map stands at their home.

The panel on top shows the exact same fifteen people, grouped by commute time and stacked vertically whenever several people have similar commutes.
"""),
code("""
from seminarlab.lab3.worlds import COMMUTE, SCENERY, World, Hump, mystery
from seminarlab.lab3.humps import fit_humps
from seminarlab.lab3.cityplots import draw_city
from seminarlab.lab3.worldplots import draw_gallery, draw_ink, draw_next_words

draw_city(COMMUTE, people=fifteen, colour_groups=True, span=(-4, 72), **SCENERY,
          title="Fifteen commuters: at home on the map, and stacked by commute time");
"""),
md("""
Blue figures live in Old Town, and orange ones live in Hillside. Notice the faint blue curve in the background: let's see what happens when we sample 300 commuters instead of 15.
"""),
code("""
draw_city(COMMUTE, people=COMMUTE.ask(300, seed=1), colour_groups=True, span=(-4, 72), **SCENERY,
          title="Three hundred commuters, tracing out the city's distribution");
"""),
md("""
With 300 people, the stacked crowd starts to fill in that blue curve cleanly. That outline is the **distribution**, showing which commute times are common and which are rare. Three things stand out right away:

- There are **two humps**, matching the two neighbourhoods.
- The Hillside hump is **wider** than the Old Town one, because train rides vary more from day to day than a short walk does.
- Between the two humps sits an empty **valley**, which lines up with the river on the map since nobody lives there. Keep that gap in mind; it will come up again shortly.
"""),
md("""
## 2. Distributions in real data

Commute times are obviously a toy example, so let's look at a few real datasets. Almost anything you can count or measure has a distribution like this underneath it.

First, **language**, using the text of *Alice's Adventures in Wonderland*.
"""),
code("""
draw_gallery("language");
"""),
md("""
- **Letters:** Letter frequencies are far from even; `e` shows up more than a hundred times as often as `z`.
- **Word lengths:** Most words cluster around three or four letters, with a long tail of rarer, longer words.
- **Most common words:** A few everyday words (`the`, `and`, `to`) appear constantly, followed by a steep drop into a long tail of much rarer words.

Next, **images**: a colour photograph alongside a dataset of 1,797 handwritten digits.
"""),
code("""
draw_gallery("images");
"""),
md("""
- **Colours in the photograph:** Grouping the pixels by hue produces two main humps (the orange of the flower and the blue-green of the leaves), while colours like purple and yellow barely appear at all.
- **Pixel darkness in handwritten digits:** Most of a digit image is blank white paper, creating one tall spike on the left, plus a smaller bump for dark ink strokes and little grey in between.

A distribution doesn't have to be a curve along a single line either. If we average all the handwritten `7`s in the dataset together, we get a two-dimensional distribution over the page:
"""),
code("""
draw_ink(7);
"""),
md("""
Darker squares show where writers usually put ink, and pale squares show where ink rarely lands. No single person wrote that final image on the right; it's the average across every `7` in the dataset, showing the shape the different writers share. Try changing `7` to another digit and running the cell again.

Finally, three examples from **medicine and chemistry**:
"""),
code("""
draw_gallery("medicine and chemistry");
"""),
md("""
- **Blood pressure in 442 diabetes patients:** A single hump, with most patients clustered near the middle.
- **569 breast tumours (cell nucleus size):** Like our city, this splits into two humps (benign and malignant), except here the two groups **overlap**. A mid-sized nucleus could belong to either category, which is why diagnosis is difficult for both doctors and algorithms.
- **178 wines from three grape varieties:** Measuring one family of molecules (flavonoids) separates the wines into three distinct humps, one for each grape.

Thinking of data in terms of distributions works just as well for text, images, medical measurements, and chemistry as it does for our toy city. In many cases, the humps reflect real underlying categories: two neighbourhoods, benign versus malignant tumours, or three varieties of grape. The rest of today's notebooks look at language and images from this point of view.
"""),
md("""
## 3. Hiding the map

In Section 1 we could see the whole map because we designed the city ourselves. In real problems you never get handed the true distribution; you only get to collect observations. To simulate that, we've covered the map in fog so the neighbourhoods, river, and railway are hidden. All you can do is stop commuters and ask how long their trip took.

Each figure below is one person you surveyed. Move **people** to change your sample size, and move **ask_again** to draw a fresh sample from the same city.
"""),
form("""
#@title Ask people { run: "auto" }
people = 20  #@param {type:"slider", min:5, max:2000, step:5}
ask_again = 1  #@param {type:"slider", min:1, max:20, step:1}

answers = COMMUTE.ask(people, seed=ask_again)
draw_city(people=answers, city_map="fog", span=(-4, 72), title=f"{people} commuters surveyed (sample {ask_again}), map hidden");
"""),
md("""
Leave **people** at 20 and slide **ask_again** back and forth a few times. Even though the underlying city hasn't changed, the sample looks noticeably different each time.

Now pull **people** upward (the commuters you've already surveyed stay where they are while new ones join). By the time you reach 2,000 people, both humps are easy to see, the river shows up as an empty strip in the fog, and drawing a new sample barely changes the overall picture.

Notice what this shows: **a dataset isn't the world itself, just a sample taken from it**, and when that sample is small, it can look quite different from the true distribution.

### Game: guess the hidden world

Below are five mystery distributions you haven't seen yet. Try playing through a couple of them like this:

1. Pick a **world_number** (1 to 5) and leave **people** at 10.
2. Looking only at those ten observations, sketch on paper what you think the full distribution looks like.
3. Move **people** up slowly, revising your sketch as more data comes in.
4. Once you're happy with your guess, tick **show_the_world** to reveal the truth. How many people did you need before your sketch was close?
"""),
form("""
#@title Guess the world { run: "auto" }
world_number = 1  #@param [1, 2, 3, 4, 5] {type:"raw"}
people = 10  #@param {type:"slider", min:10, max:2000, step:10}
show_the_world = False  #@param {type:"boolean"}

line, hidden = mystery(world_number)
draw_city(hidden if show_the_world else None, people=hidden.ask(people, seed=world_number), city_map=None, span=(-20, 120),
          title=f"World {world_number}: {line}" if show_the_world else f"World {world_number}: {people} people. What does the whole crowd look like?");
"""),
md("""
**World 2** is especially worth paying attention to. It has a small minority group sitting far away from the main crowd. With only ten observations, you'll often miss that group completely, leaving no hint in the data that it exists at all.
"""),
md("""
## 4. Fitting a model to the data

When you sketched a curve through the observations by hand, you were doing informally what a statistical **model** does by rule. The model below assumes that the distribution is made up of a fixed number of bell-shaped humps, and it adjusts their positions and widths to fit the sample as closely as possible. You decide how many humps it is allowed to use.

We've lifted the fog on our commuter city so you can compare the model against reality (though the model itself only sees the surveyed commuters, never the map or the blue curve). The thick red line is the model's estimate, each red triangle marks the centre of one of its humps, and when you use two or more humps, the thin red curves show each hump on its own.
"""),
form("""
#@title Fit a model { run: "auto" }
humps = 1  #@param {type:"slider", min:1, max:10, step:1}
people = 200  #@param {type:"slider", min:20, max:2000, step:20}

answers = COMMUTE.ask(people, seed=1)
model = fit_humps(answers, humps)
draw_city(COMMUTE, people=answers, model=model, span=(-25, 90), **SCENERY,
          title=f"A model with {humps} hump{'s' if humps > 1 else ''}, fitted to {people} people");
print(f"Commutes between 25 and 35 minutes: the model predicts {model.share_between(25, 35):.1%}, while the real city has {COMMUTE.share_between(25, 35):.1%}.")
"""),
md("""
Try stepping through these four settings and see how the model behaves:

- **One hump (200 people):** Forced to use a single hump, the model places its peak around 35 minutes, right over the river where almost nobody lives. It predicts that roughly one in five commuters takes between 25 and 35 minutes, when the real figure is under one in two hundred. Rather than being mildly off, it describes a fictional "average commuter" who neither walks nor takes the train.
- **Two humps (200 people):** Move **humps** to 2, and the red curve lines up closely with the blue shape. Nobody told the model about Old Town or Hillside; it recovered both groups straight from the commute times.
- **Three to six humps (200 people):** Increase **humps** one step at a time and watch the red triangles. Rather than inventing a third neighbourhood out of thin air, the model packs the extra humps into Old Town and Hillside (with three humps, for example, two of them split Hillside between them while their combined outline stays almost the same). When you have plenty of data, extra humps mostly just make the curve slightly bumpier.
- **Ten humps, 20 people:** Now drop **people** to 20 and push **humps** up to 10. With so little data, the extra flexibility hurts: the red curve breaks into sharp spikes sitting right on top of small clusters of people. The model has memorised those 20 observations, so if you surveyed 20 different people, its spikes would land in the wrong places. (Keep this example in mind for Part D, where we'll look at overfitting.)

So a model can go wrong in two opposite ways: if it's too rigid, it can't capture the real shape of the world; if it's too flexible for the amount of data available, it ends up chasing the quirks of the sample instead.
"""),
md("""
## 5. Generating new examples

Once you've fitted a model of a distribution, you can do something a plain table of data can't: you can sample new examples from it, creating synthetic commuters whom nobody ever interviewed. The cell below draws 1,000 synthetic commuters from whichever model you last fitted in Section 4, prints the first fifteen, and places all 1,000 onto the real city map.
"""),
code("""
invented = model.ask(1000, seed=0)
print(f"The model has {len(model.humps)} hump(s). Fifteen commuters it generated:")
print([round(t) for t in invented[:15]])
print()
print(f"Of 1,000 generated commuters, {np.sum((invented > 25) & (invented < 35))} live in the river (in the real city it would be about {1000 * COMMUTE.share_between(25, 35):.0f}).")
print(f"And {np.sum(invented < 0)} of them arrive at work before they leave home.")
draw_city(COMMUTE, invented=invented, span=(-25, 90), **SCENERY,
          title="1,000 commuters generated by the model (red), shown on the real city map");
"""),
md("""
First, make sure Section 4 is set to **humps = 1** and **people = 200**, then run the cell above. Look at where the red figures land on the map: nearly 200 of them are standing in the river, and a few dozen sit to the left of the office with negative commute times. If you didn't have the real map to check against, nothing in the generated crowd alone would warn you that those commuters make no sense.

Now go back to Section 4, set **humps** to 2, and re-run the cell above. This time the generated commuters settle into Old Town and Hillside, and the synthetic crowd looks very close to the real one.

Systems that generate text or images work in much the same way: they learn a model of a distribution (over sentences or images) and draw new samples from it. How convincing the outputs are depends on how closely the model matches the real distribution, which we'll explore with text in Part B.
"""),
md("""
## 6. Try changing the city

Suppose the city builds a new neighbourhood along the river bank, Riverside, where 10% of commuters live and cycle to work in about 28 minutes. Run the cell below to see what happens when you fit a two-hump model to this three-neighbourhood city.

A few things to try in the code:

- Change `humps=2` to `humps=3`. Does the model manage to find the cyclists?
- Make cyclists much rarer by changing their `share` from `0.1` to `0.02`. Does a three-hump model still spot them, and how many people do you have to survey (`my_world.ask(...)`) before it does?
- Build your own city by editing or adding `Hump(...)` entries. Each neighbourhood just needs a name, a share of the population, a centre (average commute), and a spread.
"""),
code("""
my_world = World((
    Hump("Old Town, on foot",  share=0.4, centre=12, spread=3),
    Hump("Hillside, by train", share=0.5, centre=50, spread=6),
    Hump("Riverside, by bike", share=0.1, centre=28, spread=3),      # new: the cyclists
))

answers = my_world.ask(300, seed=1)                      # how many people we ask
my_model = fit_humps(answers, humps=2)                   # how many humps the model may use
draw_city(my_world, people=answers, model=my_model, colour_groups=True, span=(-4, 72), **SCENERY,
          title="A city with cyclists, fitted with a two-hump model");
"""),
md("""
## 7. From numbers to words

Before moving on to Part B, let's look at one last distribution, this time over words rather than numbers. Pick a word in *Alice's Adventures in Wonderland* and look at which words tend to follow it:
"""),
code("""
draw_next_words("the");
"""),
md("""
In this book, `the` is followed by 451 different words; even the most frequent one (`queen`) accounts for only 65 out of 1,643 occurrences. The probability is spread thinly across hundreds of possibilities.

Try replacing `"the"` with `"white"`, `"went"`, `"i"`, or any other word from the book. Notice how much the shape changes: after some words almost anything can follow, while after others you can practically guess the next word already. In 1948, Claude Shannon turned that difference into a single number, and that's where we pick up in Part B.
"""),
md("""
## For the room

Here is how Leo Breiman opens the paper we read for today:

> "Statistics starts with data. Think of the data as being generated by a black box in which a vector of input variables x (independent variables) go in one side, and on the other side the response variables y come out. Inside the black box, nature functions to associate the predictor variables with the response variables"
>
> — Breiman, *Statistical Modeling: The Two Cultures*, section 1

Throughout this notebook we were cheating a little: we could peek inside the black box whenever we wanted, because we built the city ourselves. That's the only reason we could tell right away that the one-hump model was wrong and the two-hump model was right.

In real problems you never get to open the box; you only have the sample you collected and the model you fitted, never the map underneath. Two questions to discuss together:

1. Without seeing the real map, how could you tell whether your model is behaving like the one-hump model (missing the real structure) or the ten-hump model (just memorising the sample)?
2. For commute times in a small city, it feels reasonable to assume there is a clean underlying distribution waiting to be found. Does that same assumption feel just as convincing when the "world" is English text, or handwritten 7s?
"""),
]
