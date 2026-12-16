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

fifteen = [one_commuter() for _ in range(15)]
print([round(minutes) for minutes in fifteen])
"""),
md("""
Fifteen people, fifteen numbers. But they are people, so let us look at them as people.

Below is the city. The **map** at the bottom is drawn in minutes, not in kilometres: the further right a home is, the longer it takes to get to work. Old Town is close, and people walk. Hillside is across the river, and people take the train. Each figure stands at home.

The **crowd** on top is the same fifteen people. They have left the map and lined up by commute time. People with the same commute stand on each other's shoulders.
"""),
code("""
from seminarlab.lab3.worlds import COMMUTE, SCENERY, World, Hump, mystery
from seminarlab.lab3.humps import fit_humps
from seminarlab.lab3.cityplots import draw_city
from seminarlab.lab3.worldplots import draw_gallery, draw_ink, draw_next_words

draw_city(COMMUTE, people=fifteen, colour_groups=True, span=(-4, 72), **SCENERY,
          title="Fifteen people: at home on the map, and lined up by commute time");
"""),
md("""
Blue figures live in Old Town, orange ones in Hillside. The thin blue line behind the crowd is where this is heading. Here are three hundred people.
"""),
code("""
draw_city(COMMUTE, people=COMMUTE.ask(300, seed=1), colour_groups=True, span=(-4, 72), **SCENERY,
          title="Three hundred people. The outline of the crowd is the shape of the city.");
"""),
md("""
Look at the outline of the crowd. That outline is the **distribution**: it says which commutes are common and which are rare. Read three things off it.

- There are **two humps**, because there are two neighbourhoods.
- The Hillside hump is **wider**. Trains are late more often than feet are.
- Between the humps is a **valley**, and on the map you see why: that is the river. Nobody lives in the river. Remember the valley.
"""),
md("""
## 2. They are everywhere

Commute times are a toy. The same kind of shape sits under almost anything you can count or measure. Here is a small gallery with three rooms. Everything in it is real data.

**Language.** One English book, *Alice's Adventures in Wonderland*.
"""),
code("""
draw_gallery("language");
"""),
md("""
- **Letters.** Not all letters are equal. `e` is used more than a hundred times as often as `z`.
- **Letters per word.** One hump, around three letters, and a tail of long words.
- **The most used words.** A few giants (`the`, `and`, `to`) and then a tail that never seems to end. Most words are rare.

**Images.** A photograph, and 1,797 digits written by hand.
"""),
code("""
draw_gallery("images");
"""),
md("""
- **The colours of the photograph.** Take every pixel and ask what colour it is. Two humps: the orange of the flower and the blue-green of the leaves. Almost no pixel is purple or yellow.
- **Pixels of handwritten digits.** Most of a picture is blank paper: one tall hump at the left. Then a small second hump at full ink, and little in between.

A distribution does not have to be a curve. Lay all the handwritten 7s on top of each other:
"""),
code("""
draw_ink(7);
"""),
md("""
Dark where ink is common, pale where it is rare. Nobody wrote that last picture. It is what all the writers have in common. Change the `7` to another digit and run it again.

**Medicine and chemistry.** Patients, tumours and wines.
"""),
code("""
draw_gallery("medicine and chemistry");
"""),
md("""
- **Blood pressure of 442 diabetes patients.** One hump. Most people are near the middle.
- **569 breast tumours.** How big the cell nuclei are, seen under a microscope. Two humps, like the city: the benign ones and the malignant ones. But here the humps **overlap**. A nucleus of middle size could be either. That overlap is why diagnosis is hard, for a doctor and for a machine.
- **178 wines from three kinds of grape.** How much of one family of molecules, the flavonoids, is in each. Three humps, one per grape.

So "the world is a distribution" is not a claim about commuters. It is a way of looking at letters, pictures, patients and molecules. In each case the humps come from **kinds of things**: two neighbourhoods, two kinds of tumour, three grapes. Find the humps and you have found the kinds. The next four notebooks look at language and images this way.
"""),
md("""
## 3. Now hide it

In section 1 you saw the map because we built the city. Nobody is handed the map of a real city. So now fog comes down. The neighbourhoods, the river and the railway are gone. What you can still do is stop people and ask how long they need.

Each figure below is one person who answered. Move **people** to ask more. Move **ask_again** to send the interviewer out a second time, to other people.
"""),
form("""
#@title Ask people { run: "auto" }
people = 20  #@param {type:"slider", min:5, max:2000, step:5}
ask_again = 1  #@param {type:"slider", min:1, max:20, step:1}

answers = COMMUTE.ask(people, seed=ask_again)
draw_city(people=answers, city_map="fog", span=(-4, 72), title=f"{people} people asked (attempt {ask_again}). No map, only answers.");
"""),
md("""
With 20 people, move **ask_again** a few times. The crowd looks different every time. Same city, different people.

Then pull **people** up. The ones you already asked stay where they are and new ones join. With 2,000 people the two humps are plain to see, the river shows as an empty strip in the fog, and asking again changes almost nothing.

That is the first lesson of the afternoon. **Data is not the world. It is a handful taken from the world**, and a small handful can look quite unlike it.

### Game: guess the world

Now a world you have not seen. There are five. Play like this.

1. Pick a **world_number**. Leave **people** at 10.
2. Look at the ten people. On paper, sketch the outline you think the whole crowd has.
3. Move **people** up slowly. Change your sketch when you have to.
4. Tick **show_the_world**. How many people did you need before your sketch was right?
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
World 2 is the one to talk about. It has a small group far away from the crowd. With ten people you often do not meet a single one of them, and then nothing in your data says they exist.
"""),
md("""
## 4. Guess the shape from the people

Sketching by hand is what a **model** does by rule. Here the rule is simple: *the crowd is made of humps; find the humps that fit these people best.* You decide how many humps the model may use.

Back in the city, with the fog lifted so that you can judge. The thick red line is the model's guess. Each red triangle marks the middle of one of its humps, and from two humps on, a thin red line shows each hump by itself. The blue shape and the map are the truth, which the model never sees.
"""),
form("""
#@title Fit a model { run: "auto" }
humps = 1  #@param {type:"slider", min:1, max:10, step:1}
people = 200  #@param {type:"slider", min:20, max:2000, step:20}

answers = COMMUTE.ask(people, seed=1)
model = fit_humps(answers, humps)
draw_city(COMMUTE, people=answers, model=model, span=(-25, 90), **SCENERY,
          title=f"A model with {humps} hump{'s' if humps > 1 else ''}, fitted to {people} people");
print(f"Who needs between 25 and 35 minutes?   The model says {model.share_between(25, 35):.1%} of the city.   The truth: {COMMUTE.share_between(25, 35):.1%}.")
"""),
md("""
**One hump.** The model does the sensible thing with one hump: it puts it in the middle. Its peak sits near 35 minutes, right over the river, where almost nobody is. It says that about one person in five needs between 25 and 35 minutes. The truth is fewer than one in two hundred. The model is not a little off. It describes a city that does not exist, and it describes it with complete confidence. This is the "average commuter", who is neither a walker nor a train rider.

**Two humps.** Move **humps** to 2. The red line lies on the blue shape. The model was told nothing about Old Town or Hillside. It found the two groups in the answers.

**Three humps and more.** Now go up one step at a time, 3, 4, 5, 6, and watch the triangles. You might expect a third hump to find a third place. It does not. There are people in two places only, so the extra humps crowd into Old Town and Hillside and share them. With three humps, two of them split Hillside between them, and together they draw almost the same outline as one did. The model never invents a third neighbourhood. With plenty of people, extra humps are mostly wasted; the line only gets a little bumpier.

**Ten humps, twenty people.** With few people the extra humps do harm. Set **humps** to 10 and **people** to 20. The red line breaks into spikes, one on each little cluster of people. This model has learned those 20 people by heart. Ask 20 other people and its spikes are in the wrong places. More freedom did not bring it closer to the world; it brought it closer to the handful. Keep this picture for Part D.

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
print(f"Of 1000 invented commuters, {np.sum((invented > 25) & (invented < 35))} live in the river.   In the real city it would be about {1000 * COMMUTE.share_between(25, 35):.0f}.")
print(f"And {np.sum(invented < 0)} of them arrive at work before they leave home.")
draw_city(COMMUTE, invented=invented, span=(-25, 90), **SCENERY,
          title="A thousand people the model made up (red), in the real city");
"""),
md("""
Run it with the one-hump model first (set **humps** to 1 and **people** to 200 in section 4, then run the cell above again). Look at the map. Nearly two hundred of its people live in the river. A few dozen stand to the left of the office: their commute is less than zero minutes. A wrong model makes wrong people, and if you had only the red crowd and no map, nothing would tell you so.

Then set **humps** to 2 and run it again. The invented people move into Old Town and Hillside, and the red crowd is hard to tell from the real one.

A machine that writes text or paints pictures is doing this. It has a model of the distribution of sentences or of images, and it makes new ones from the model. How good they are depends on how close the model is to the world. Part B does it with letters.
"""),
md("""
## 6. Change the world

**Try this.** The city builds a new neighbourhood on the river bank, Riverside. One person in ten now lives there and cycles to work, about 28 minutes. Run the cell. A two-hump model has no room for them.

- Change `humps=2` to `humps=3`. Does the model find the cyclists?
- Now make cyclists rare: `share=0.02`. Does it still find them? How many people do you have to ask before it does?
- Build your own city. A neighbourhood is a name, a share of the people, a centre and a spread. Add as many as you like.
"""),
code("""
my_world = World((
    Hump("Old Town, on foot",  share=0.4, centre=12, spread=3),
    Hump("Hillside, by train", share=0.5, centre=50, spread=6),
    Hump("Riverside, by bike", share=0.1, centre=28, spread=3),      # new: the cyclists
))

answers = my_world.ask(300, seed=1)                      # how many people we ask
model = fit_humps(answers, humps=2)                      # how many humps the model may use
draw_city(my_world, people=answers, model=model, colour_groups=True, span=(-4, 72), **SCENERY,
          title="A city with cyclists, and a model that has no room for them");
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

Outside this notebook nobody opens the box. You have the people you asked and the red line, and never the map. So how would you find out that your model is the one-hump model? And for commute times it is easy to believe there is a shape to find. Is it as easy to believe for "English", or for "a handwritten 7"?
"""),
]
