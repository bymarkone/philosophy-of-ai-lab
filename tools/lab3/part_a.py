from tools.nb import code, form, md, setup


def cells():
    return [
md("""
# Part A — What is out there?

In Lab 2 the network learned from examples. We never asked where the examples come from.

Today's four papers all start from the same answer. There is a world out there, and it produces examples. It produces some of them often and some of them rarely. That pattern of often and rarely has a name: a **distribution**. Learning from data means guessing that pattern from the examples you happened to get.

This notebook has no paper of its own. It builds the one idea the other four need. You will make a small world, look at it, hide it, and then try to get it back from data.

Some cells have **sliders**. Move one and the cell runs again by itself. If you want to see the code behind a slider cell, double-click it.
"""),
setup(),
md("""
## 1. A world you can see

A small city. People go to work. Four in ten walk, and that takes about 12 minutes. The rest take the train, and that takes about 50.

Here is that world as a recipe. It is the only code in this notebook you need to read.
"""),
code("""
import numpy as np
rng = np.random.default_rng(1)

def one_commuter():
    if rng.random() < 0.4:              # 4 in 10 walk
        return rng.normal(12, 3)        # about 12 minutes, give or take 3
    return rng.normal(50, 6)            # the rest take the train: about 50, give or take 6

print([round(one_commuter()) for _ in range(15)])
"""),
md("""
Fifteen people, fifteen numbers. Run the cell again and you meet fifteen other people.

Now the same world as a picture. Along the bottom: minutes. The height says how common that commute is.
"""),
code("""
from seminarlab.lab3.worlds import COMMUTE, World, Hump, mystery
from seminarlab.lab3.humps import fit_humps
from seminarlab.lab3.worldplots import draw_world, draw_gallery, draw_next_words

draw_world(COMMUTE, title="The city: a hump of walkers, a hump of train riders, and a valley between");
"""),
md("""
That shape is the distribution. Read three things off it.

- There are **two humps**, because there are two kinds of commuter.
- The train hump is **wider**. Trains are late more often than feet are.
- Between the humps is a **valley**. Almost nobody needs 30 minutes. Remember the valley.
"""),
md("""
## 2. They are everywhere

Commute times are a toy. The same kind of shape sits under almost anything you can count. Pick a picture from the menu. All five are made from real data: one English book (*Alice's Adventures in Wonderland*) and 1,797 digits written by hand.
"""),
form("""
#@title Distributions are everywhere { run: "auto" }
picture = "letters in English"  #@param ["letters in English", "how long words are", "how often each word is used", "how dark a pixel is", "where the ink of a 7 falls"]

draw_gallery(picture);
"""),
md("""
What to look for in each one.

- **Letters in English.** Not all letters are equal. `e` is used more than a hundred times as often as `z`.
- **How long words are.** One hump, around three letters, and a tail of long words.
- **How often each word is used.** A few giants (`the`, `and`, `to`) and then a tail that never seems to end. Most words are rare.
- **How dark a pixel is.** Most of a picture is blank paper: one tall hump at the left. Then a small second hump at full ink, and little in between.
- **Where the ink of a 7 falls.** A distribution does not have to be a curve. Lay all the 7s on top of each other and you get a picture: dark where ink is common, pale where it is rare. Nobody wrote that last picture. It is what all the writers have in common.

So "the world is a distribution" is not a claim about commuters. It is a way of looking at letters, words and pictures too. The next four notebooks look at language and images this way.
"""),
md("""
## 3. Now hide it

In section 1 you saw the shape because we built the city. Nobody ever sees the shape of a real city. What you can do is ask people.

Each dot below is one person's answer. Move **people** to ask more. Move **ask_again** to send the interviewer out a second time, to other people.
"""),
form("""
#@title Ask people { run: "auto" }
people = 20  #@param {type:"slider", min:5, max:2000, step:5}
ask_again = 1  #@param {type:"slider", min:1, max:20, step:1}

answers = COMMUTE.ask(people, seed=ask_again)
draw_world(sample=answers, span=(-10, 75), title=f"{people} people asked (attempt {ask_again}). No shape, only dots.");
"""),
md("""
With 20 people, move **ask_again** a few times. The dots land somewhere else every time. Same city, different data.

Then pull **people** up. From 50 on the notebook also stacks the dots into grey bars. With 2,000 people the two humps are plain to see, and asking again changes almost nothing.

That is the first lesson of the afternoon. **Data is not the world. It is a handful taken from the world**, and a small handful can look quite unlike it.

### Game: guess the world

Now a world you have not seen. There are five. Play like this.

1. Pick a **world_number**. Leave **people** at 10.
2. Look at the ten dots. On paper, sketch the shape you think made them.
3. Move **people** up slowly. Change your sketch when you have to.
4. Tick **show_the_world**. How many people did you need before your sketch was right?
"""),
form("""
#@title Guess the world { run: "auto" }
world_number = 1  #@param [1, 2, 3, 4, 5] {type:"raw"}
people = 10  #@param {type:"slider", min:10, max:2000, step:10}
show_the_world = False  #@param {type:"boolean"}

line, hidden = mystery(world_number)
draw_world(hidden if show_the_world else None, sample=hidden.ask(people, seed=world_number), span=(-20, 120),
           title=f"World {world_number}: {line}" if show_the_world else f"World {world_number}: {people} dots. What made them?");
"""),
md("""
World 2 is the one to talk about. It has a small group far away from the crowd. With ten dots you often do not get a single one of them, and then nothing in your data says they exist.
"""),
md("""
## 4. Guess the shape from the dots

Sketching by hand is what a **model** does by rule. Here the rule is simple: *the world is made of humps; find the humps that fit the dots best.* You decide how many humps the model may use.

Back in the city. The red line is the model's guess. The blue shape is the truth, which the model never sees; we draw it only so that you can judge the guess.
"""),
form("""
#@title Fit a model { run: "auto" }
humps = 1  #@param {type:"slider", min:1, max:10, step:1}
people = 200  #@param {type:"slider", min:20, max:2000, step:20}

answers = COMMUTE.ask(people, seed=1)
model = fit_humps(answers, humps)
draw_world(COMMUTE, sample=answers, model=model, span=(-25, 90),
           title=f"A model with {humps} hump{'s' if humps > 1 else ''}, fitted to {people} people");
print(f"Who needs between 25 and 35 minutes?   The model says {model.share_between(25, 35):.1%} of the city.   The truth: {COMMUTE.share_between(25, 35):.1%}.")
"""),
md("""
**One hump.** The model does the sensible thing with one hump: it puts it in the middle. Its peak sits near 35 minutes, at the bottom of the valley, where almost nobody is. It says that about one person in five needs between 25 and 35 minutes. The truth is fewer than one in two hundred. The model is not a little off. It describes a city that does not exist, and it describes it with complete confidence. This is the "average commuter", who is neither a walker nor a train rider.

**Two humps.** Move **humps** to 2. The red line lies on the blue shape. The model was told nothing about walking or trains. It found the two groups in the dots.

**Ten humps.** Now set **humps** to 10 and **people** to 20. The red line breaks into spikes, one on each little cluster of dots. This model has learned those 20 people by heart. Ask 20 other people and its spikes are in the wrong places. More freedom did not bring it closer to the world; it brought it closer to the handful. Keep this picture for Part D.

So there are two ways to be wrong. Too stiff, and the model cannot take the shape of the world. Too free, and it takes the shape of the data instead.
"""),
md("""
## 5. Make new people

A model of a distribution can do something a table of data cannot. It can produce new examples: commuters nobody interviewed. Here are fifteen from the model you just fitted, and then a thousand.
"""),
code("""
invented = model.ask(1000, seed=0)
print(f"The model has {len(model.humps)} hump(s). Fifteen commuters it made up:")
print([round(t) for t in invented[:15]])
print()
print(f"Of 1000 invented commuters, {np.sum((invented > 25) & (invented < 35))} need between 25 and 35 minutes.   In the real city it would be about {1000 * COMMUTE.share_between(25, 35):.0f}.")
print(f"And {np.sum(invented < 0)} of them arrive before they leave home.")
draw_world(COMMUTE, sample=invented, span=(-25, 90), sample_label="commuters the model made up",
           title="A thousand invented commuters (grey) against the real city (blue)");
"""),
md("""
Run it with the one-hump model first (set **humps** to 1 and **people** to 200 in section 4, then run the cell above again). Nearly two hundred of its commuters live in the valley, and a few dozen have a commute of less than zero minutes. A wrong model makes wrong people, and nothing in the people tells you so.

Then set **humps** to 2 and run it again. The invented crowd is hard to tell from the real one.

A machine that writes text or paints pictures is doing this. It has a model of the distribution of sentences or of images, and it makes new ones from the model. How good they are depends on how close the model is to the world. Part B does it with letters.
"""),
md("""
## 6. Change the world

**Try this.** The city gets a bicycle lane. One person in ten now cycles, about 28 minutes, right in the valley. Run the cell. A two-hump model cannot see them.

- Change `humps=2` to `humps=3`. Does the model find the cyclists?
- Now make cyclists rare: `share=0.02`. Does it still find them? How many people do you have to ask before it does?
- Build your own world. A hump is a name, a share, a centre and a spread. Add as many as you like.
"""),
code("""
my_world = World((
    Hump("walk",  share=0.4, centre=12, spread=3),
    Hump("train", share=0.5, centre=50, spread=6),
    Hump("bike",  share=0.1, centre=28, spread=3),      # new: the cyclists
))

answers = my_world.ask(300, seed=1)                      # how many people we ask
model = fit_humps(answers, humps=2)                      # how many humps the model may use
draw_world(my_world, sample=answers, model=model, span=(-10, 80), title="A city with cyclists, and a model that has no room for them");
"""),
md("""
## 7. From numbers to words

One more distribution, to hand over to Part B. Take a word and ask: in this book, what comes next?
"""),
code("""
draw_next_words("the");
"""),
md("""
After `the`, the book goes on in 451 different ways. `queen` is the most common and still only 65 of 1,643. That is a distribution with a great many small humps.

**Try this.** Change `"the"` to `"white"`. Then to `"went"`, to `"i"`, or to any word you like. After some words almost anything can follow. After others you already know what is coming. Shannon turned that difference into a number in 1948, and that is Part B.
"""),
md("""
## For the room

This is how Breiman opens the paper you read for today:

> "Statistics starts with data. Think of the data as being generated by a black box in which a vector of input variables x (independent variables) go in one side, and on the other side the response variables y come out. Inside the black box, nature functions to associate the predictor variables with the response variables"
>
> — Breiman, *Statistical Modeling: The Two Cultures*, section 1

In this notebook you could open the box whenever you liked, because you built it. That is the only reason you could say the one-hump model was wrong and the two-hump model was right.

Outside this notebook nobody opens the box. You have the dots and the red line, and never the blue shape. So how would you find out that your model is the one-hump model? And for commute times it is easy to believe there is a shape to find. Is it as easy to believe for "English", or for "a handwritten 7"?
"""),
]
