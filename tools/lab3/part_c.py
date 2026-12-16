from tools.nb import code, form, md, raw, setup

MENU = ('["ink in total", "ink in the top half", "ink in the bottom half", "ink on the left", "ink on the right", '
        '"ink in the top right corner", "ink in the bottom left corner", "ink in the middle", "left and right alike", '
        '"top and bottom alike", "strokes across the middle", "paper closed in by ink", "my own measurement"]')
MENU_OR_NONE = MENU.replace('["', '["(none)", "', 1)

# the sample picture for each row of pixelchain.OTHER_PICTURES, in the same order (made by tools/lab3/samples.py)
SAMPLES = ("3x3-bw", "8x8-bw", "8x8-grey", "9x9-bw", "64x64-bw", "3x3-colour", "9x9-colour", "64x64-colour")


def size_table() -> str:
    """The table of sizes as markdown: a sample picture and the count for each kind of picture."""
    from seminarlab.lab3 import pixelchain

    rows = pixelchain.numbers_for_other_pictures()
    if len(rows) != len(SAMPLES):
        raise ValueError("Every row of the table needs one sample picture.")
    lines = ["| | picture | each pixel is | number of parameters of the full joint |", "|---|---|---|---|"]
    lines += [f'| <img src="{raw(f"labs/lab3/img/{sample}.png")}" width="72"> | {picture} | {pixel_is} | {number} |'
              for sample, (picture, pixel_is, number) in zip(SAMPLES, rows)]
    return "\n".join(lines)


def cells():
    return [
md("""
# Part C — Who decides what matters?

Part B's machine read a book and nobody told it what a word is. It worked on letters, and letters come ready-made: there are 27 of them. A picture does not come that way. A picture is a grid of grey squares. Before any machine can learn from pictures, somebody has to decide what to look at in them.

There are two answers. A person decides, or the machine does. In 2001 the statistician Leo Breiman said that these two answers split his field into two cultures. This notebook lets you try both, on the same pictures.
"""),
setup(),
md("""
## 1. The task

Handwritten digits. 1,797 small pictures, written by 43 people. The task is the one a post office has: which digit is this?
"""),
code("""
from seminarlab.lab3 import cultures, measures
from seminarlab.lab3.chainplots import draw_chain_line
from seminarlab.lab3.digitplots import draw_examples, draw_line_up, draw_map, draw_both_maps, draw_hidden, draw_race

draw_examples();
"""),
md("""
We split the pictures once. 1,200 are for learning. The other 597 are put aside, and nobody learns from them. Every score in this notebook is counted on those 597 **new pictures**. Part B is the reason: a machine can know its book by heart and still be poor on a sentence it has not read.

Ten digits, so a blind guess is right 10% of the time.
"""),
md("""
## 2. Why not just count?

Part A said: what is out there is a distribution. So there is a distribution of handwritten 3s. Part B's machine learned a book by counting what follows what. Let us learn the 3 the same way, with pixels in place of letters.

To keep it small, make every pixel either **black** or **white**. Read the picture like a page, left to right and top to bottom, and call the pixels X1, X2, and so on up to X64. Then the chance of a whole picture is a chain:

> P(X1) × P(X2 | X1) × P(X3 | X1, X2) × … × P(X64 | X1, …, X63)

Read `P(X2=black | X1=white)` as: among the pictures where pixel 1 is white, in what share is pixel 2 black? The chain assumes nothing. It is true of any distribution at all. To learn the 3 we only have to fill in the numbers, and each number is a count.

Here is one line of that table, drawn on a picture. The pixel with the red frame is the one being asked about. The pixels before it are what the line is given, exactly as they are in this picture. The grey pixels come later, and the line does not look at them.
"""),
form("""
#@title One line of the table, on a picture { run: "auto" }
digit = 3  #@param {type:"slider", min:0, max:9, step:1}
pixel = 6  #@param {type:"slider", min:1, max:64, step:1}
picture = 1  #@param {type:"slider", min:1, max:170, step:1}

draw_chain_line(digit, pixel, picture);
"""),
md(f"""
That was one line. The full table has a line for every pixel, in every situation the pixels before it can be in. For our digits in black and white that is 1 + 2 + 4 + … + 2^63 numbers.

Here is that count, and the same count for other pictures. The first three rows show one of our 3s. The other rows show one photograph of a flower, made as small as the row says. "Full colour" is what a screen shows: 16.7 million colours for every pixel.

{size_table()}

Only the first row is a number you could do anything with, and we have 183 pictures of a 3 to fill it from. For comparison: the atoms in the visible universe are usually put at about 10 to the power 80, a number with 81 digits. A picture of 9 by 9 pixels in full colour is smaller than an app icon, and its table would need a number with 586 digits. A photograph from a phone has millions of pixels.

So nobody can learn a picture by counting everything. Every learner has to put something much smaller in place of the full table, and that means deciding what to leave out. The rest of this notebook is two ways of deciding.
"""),
md("""
## 3. You decide what matters

How do you tell a 4 from a 6? Say it the way you would say it to a child: *a 4 is written mostly at the top, a 6 has its weight at the bottom.*

That sentence is an idea about what matters. This section takes it to a machine in three steps.

**Step 1. Turn the idea into a number.** A machine cannot use "mostly at the top". It can use a number. So add up the ink in the top half of the picture. A picture is 8 rows of 8 pixels, and each pixel is a number from 0 (paper) to 1 (full ink). Here is the whole measurement. This is the only code in this notebook you need to read.
"""),
code("""
from seminarlab.lab3 import digits

def ink_in_the_top_half(picture):
    return picture[:4].sum()                      # add up the first four rows

for digit in (4, 6):
    values = [ink_in_the_top_half(picture) for picture in digits.of(digit)]
    print(f"eight {digit}s:  " + "  ".join(f"{v:4.1f}" for v in values[:8]) + f"     all the {digit}s on average: {sum(values) / len(values):.1f}")
"""),
md("""
Every picture now has one number. On average the idea holds: a 4 has more ink in the top half than a 6. But look at the single pictures. Some 6s have more than some 4s.

**Step 2. Line the pictures up.** Below, every picture stands at its own number, like the people in Part A. Less ink at the top is on the left, more is on the right.

**Step 3. One cut.** This is all the machine does. It picks one place to cut the line. Left of the cut it says 6, right of it it says 4. It does not cut halfway between the two averages. It tries every place, counts how many of the pictures to learn from each one gets right, and keeps the best. Then it is scored on the new pictures.
"""),
form(f"""
#@title Two digits, one measurement {{ run: "auto" }}
measurement = "ink in the top half"  #@param {MENU[:-len(', "my own measurement"]')] + ']'}
digit_a = 4  #@param {{type:"slider", min:0, max:9, step:1}}
digit_b = 6  #@param {{type:"slider", min:0, max:9, step:1}}

if digit_a == digit_b:
    print("Pick two different digits to compare.")
else:
    draw_line_up(measurement, digit_a, digit_b);
"""),
md("""
Three new pictures in four. The idea is true and it is not enough: the two piles run into each other, and no cut can separate what lies in the same place.

Notice what you and the machine each did. You said what to look at. The machine only found the place to cut. And the result is a rule you can say aloud: *more than 7 of ink in the top half, and it is a 4.* Anyone can check it, argue with it, and see why it fails when it fails.

So have a better idea. What a 4 has and a 6 does not is the stroke on the upper right. Change the measurement to `ink in the top right corner`. The piles move apart and the rule gets 88% right.

**Try this.**

- Set the digits to 0 and 1 and the measurement to `paper closed in by ink`. It counts the paper pixels you cannot reach from the edge without crossing a stroke: the hole in the 0. Every new picture is right.
- Keep 0 against 1 and change the measurement to `ink in total`. The piles fall on top of each other. A 0 and a 1 use about the same amount of ink.
- 4 against 9 is the hard one. Find the best measurement you can. Even the best measurement on the list stops around 90%.

A good measurement for one pair is useless for another. That is the trouble with deciding by hand: every new question needs a new idea.
"""),
md("""
## 4. Game: all ten digits

Now the real task, all ten digits at once. One cut will not do, so the model gets a little bigger: it gives every measurement a weight for every digit, and adds up. It is still simple, and it still uses only what you hand it.

You may pick **three measurements**. The map shows where your first two put the new pictures. Digits you can tell apart end up in different places. Digits you cannot tell apart lie in one heap.

If nothing on the list is what you want, write your own. Change the cell below and run it. Then pick `my own measurement` in the menu.
"""),
code("""
def my_measurement(picture):
    return picture[5:, 4:].sum()                  # ink in the bottom right corner. Rows first, then columns.

measures.add("my own measurement", my_measurement)
"""),
form(f"""
#@title Pick three measurements {{ run: "auto" }}
measurement_1 = "ink in the top half"  #@param {MENU}
measurement_2 = "ink in total"  #@param {MENU_OR_NONE}
measurement_3 = "(none)"  #@param {MENU_OR_NONE}

picked = measures.chosen(measurement_1, measurement_2, measurement_3)
mine = cultures.by_hand(picked)
if len(picked) > 1:
    draw_map(picked);
print(f"You, with {{len(picked)}} measurement(s):          {{mine.on_new:.0%}} of the new pictures right")
print(f"A network with {{len(picked)}} hidden unit(s):      {{cultures.by_network(len(picked)).on_new:.0%}}   (your opponent; section 5 says what it is)")
print(f"A blind guess:                        {{cultures.CHANCE:.0%}}")
"""),
md("""
Play until you cannot get any higher. Look at the map each time: which digits did your measurements pull out of the heap, and which are still in it?

When you have had enough, run the next cell. It tries every possible set of three from the list, all 220 of them, and prints the ten best.
"""),
code("""
for score, names in cultures.best_sets(3):
    print(f"{score:.0%}   " + ",  ".join(names))
"""),
md("""
With three measurements from this list nobody gets above 60%. And look how close the ten best are to each other. We come back to that in section 6.
"""),
md("""
## 5. Let the machine decide

The other answer: do not measure anything. Give the machine the 64 raw pixels and let it work out what to look at.

The machine is Lab 2's network, with the training rule you wrote in Lab 2. 64 pixels go in. Ten answers come out, one per digit. In between sits the hidden layer.

Look at what a hidden unit is. It takes the 64 pixels, gives each one a weight, adds up, and says one number. That is a measurement. `ink in the top half` is exactly such a thing, with weight 1 on the top pixels and 0 on the rest. The difference is who chose the weights. You chose yours. The network starts with random ones and moves them, round after round, in whatever direction makes fewer mistakes.

So a network with three hidden units also describes each picture with three numbers. It just makes up its own.
"""),
form("""
#@title The network finds its own measurements { run: "auto" }
hidden_units = 3  #@param {type:"slider", min:1, max:16, step:1}

net = cultures.by_network(hidden_units)
draw_hidden(net);
print(f"The network with {hidden_units} hidden unit(s):  {net.on_new:.0%} of the new pictures right")
if hidden_units <= 12:
    names, best = zip(*cultures.one_at_a_time()[:hidden_units])
    print(f"By hand with {hidden_units} measurement(s):     {best[-1]:.0%}   (the best set we found, adding one measurement at a time)")
"""),
md("""
Each square is one hidden unit, drawn back onto the picture. Blue pixels switch the unit on. Red pixels switch it off. Under each one are the five new pictures it likes best.

Move the slider from 1 up to 16.

- **1 and 2.** No better than you were. One or two numbers are not enough for ten digits, whoever picks them.
- **3 and 4.** The network pulls away. With four units it gets about 89%. All twelve hand-made measurements together get 83%.
- **8 and more.** Around 96%, and it barely moves after that.

Here are both sides in one picture.
"""),
code("""
draw_race();
"""),
md("""
And here is what "its own measurements" looks like. To draw a map we need exactly two numbers for each picture, so both sides are held down to two.

- **On the left, by hand.** The two best hand-made measurements. Where a picture sits is its value on each.
- **On the right, the network.** A network with only two hidden units. Where a picture sits is what its two units say about it.

Two hidden units is a network made small on purpose. That is why it gets only about 40% here: all 64 pixels have to pass through two numbers, and two numbers cannot keep ten digits apart. The network with eight units from the slider above gets 96%, but eight numbers cannot be drawn as a map.
"""),
code("""
draw_both_maps(("ink in the top right corner", "paper closed in by ink"));
"""),
md("""
Both get fewer than half right, and by hand is even a little ahead. But look at what each did with its two numbers. The hand-made map leaves most digits in one heap along the bottom. The network pushed the 4s into one corner, the 7s into another and the 6s into a third. Nobody told it to group them. Sorting the pictures by kind is simply what makes fewer mistakes.

**A fair warning.** These digits are easy. The next cell skips the hidden layer and gives the model one weight for every pixel and digit.
"""),
code("""
print(f"One weight per pixel, no hidden layer: {cultures.weigh_the_pixels():.0%} of the new pictures right")
"""),
md("""
That is as good as the network, even a little better. So the hidden layer is not what wins here. What wins is giving up on choosing by hand, and letting the weights be learned from 1,200 examples. The hidden layer is in this notebook because it lets us ask the next question: when a machine has to describe a picture in a few numbers of its own, what does it pick?
"""),
md("""
## 6. Train it again

The network starts from random weights. **start** picks a different random start. Everything else stays the same: eight hidden units, the same pictures, the same training rule. *(The first run takes around 20 seconds on Colab while it trains all ten networks; after that, moving the slider is instant.)*
"""),
form("""
#@title Same network, another start { run: "auto" }
start = 1  #@param {type:"slider", min:1, max:10, step:1}

draw_hidden(cultures.by_network(8, start));
print("Right on new pictures, for starts 1 to 10:  " + "  ".join(f"{cultures.by_network(8, s).on_new:.0%}" for s in range(1, 11)))
"""),
md("""
Two things to see as you move the slider.

- **The score stays.** Between 95% and 97% for all ten starts.
- **The squares change.** Unit 1 of one run has nothing to do with unit 1 of the next.

Ten networks, ten different sets of measurements, one result. Breiman calls this the Rashomon Effect, after a Japanese film in which four witnesses tell four different stories of the same event:

> "What I call the Rashomon Effect is that there is often a multitude of different descriptions [equations f(x)] in a class of functions giving about the same minimum error rate."
>
> — Breiman, *Statistical Modeling: The Two Cultures*, section 8

The hand-made models do the same. The ten best sets of three in section 4 are within a few points of each other, and they do not use the same measurements.
"""),
md("""
## For the room

Breiman's paper opens like this:

> "There are two cultures in the use of statistical modeling to reach conclusions from data. One assumes that the data are generated by a given stochastic data model. The other uses algorithmic models and treats the data mechanism as unknown."

Sections 3 and 4 were the first culture, in miniature: a person says what the world is like inside, and the data only fills in a few numbers. Section 5 was the second: nobody says anything about the inside, and the machine is judged by one thing, how well it predicts new cases. In 2001 Breiman reckoned that 98% of statisticians belonged to the first.

One caution. Breiman does not talk about a machine "finding its own measurements". For him the network is a black box that predicts well, and that is all he needs from it. Reading the hidden layer as a description the machine has learned is a later way of talking, and in this notebook it is ours.

What you saw in section 5 he calls a dilemma:

> "Accuracy generally requires more complex prediction methods. Simple and interpretable functions do not make the most accurate predictors."
>
> — section 9.4

And he reports how it is usually settled:

> "My biostatistician friends tell me, 'Doctors can interpret logistic regression.' There is no way they can interpret a black box containing fifty trees hooked together. In a choice between accuracy and interpretability, they'll go for interpretability."
>
> — section 11

**For the room.** A machine reads your scan. One version gets 83 cases in 100 right and can say why, in a sentence a doctor can check. The other gets 96 right and can show you over 500 weights. Which one do you want? And does your answer change after section 6, where the first kind of machine also told ten different stories?
"""),
    ]
