from tools.nb import code, form, md, setup

MENU = ('["ink in total", "ink in the top half", "ink in the bottom half", "ink on the left", "ink on the right", '
        '"ink in the top right corner", "ink in the bottom left corner", "ink in the middle", "left and right alike", '
        '"top and bottom alike", "strokes across the middle", "paper closed in by ink", "my own measurement"]')
MENU_OR_NONE = MENU.replace('["', '["(none)", "', 1)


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
from seminarlab.lab3.chainplots import draw_chain_line, draw_whole_table
from seminarlab.lab3.digitplots import draw_examples, draw_made_up, draw_line_up, draw_map, draw_both_maps, draw_hidden, draw_race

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
md("""
Move **pixel** up one step at a time, on picture 1 of the 3s.

- **Pixel 1.** Nothing is given, so all 183 pictures count.
- **Pixel 6.** Five pixels are given. 68 pictures still agree with them.
- **Pixel 10.** 29 pictures agree.
- **Pixel 11.** One picture agrees, and it is the picture you are looking at.

From pixel 11 to pixel 64 it stays that way. The line asks what other 3s do in this situation, and no other 3 was ever in it.

Try another **picture**. Some keep company for longer, but half of the 3s are alone by pixel 29 and all but two by pixel 56. The two are pictures 17 and 127. In black and white they are the same picture, so each has the other to the last pixel.

That was one line. Here are the first lines of the table written out, all of them, for the first three pixels.
"""),
form("""
#@title The table, line by line { run: "auto" }
digit = 3  #@param {type:"slider", min:0, max:9, step:1}

from seminarlab.lab3 import pixelchain

print(f"We have {len(pixelchain.black_and_white(digit))} pictures of a {digit}.")
print()
print("\\n".join(pixelchain.first_lines(digit, pixels=3)))
print()
print("\\n".join(pixelchain.how_far_counting_gets(digit)))
"""),
md("""
Three pixels in, and four of the seven lines are already empty. The corner of a picture is white in every 3 we have, so nothing can be counted for the case that it is black.

Then look at the second table. Every pixel doubles the number of situations the table needs a line for. Pixel 16 can be in 32,768 situations, and our 3s show us 55 of them. The last pixel can be in nine billion billion situations. We have 183 pictures.

So how many numbers does the whole table hold? One for pixel 1, two for pixel 2, four for pixel 3, and so on.
"""),
code("""
print(f"1 + 2 + 4 + ... + 2**63 = {pixelchain.numbers_needed():,} numbers, for one digit")

grey = pixelchain.numbers_needed(shades=17)       # the real pictures have 17 shades of grey, not 2
print(f"With 17 shades of grey:   a number with {len(str(grey))} digits")
"""),
md("""
Eighteen billion billion numbers, to be filled in from 183 pictures. And that is for pictures the size of a thumbnail, in black and white. Shannon stopped at two letters back because "the labor involved becomes enormous". Here it is not labour that runs out. There will never be that many pictures.

### A table small enough to see

Nobody can look at a table that size. So make the picture smaller until the table fits on the screen. Cut away the outer ring of pixels and turn every block of four into one pixel, black or white. The picture is now 3 by 3. Nine pixels can make 512 different pictures, and the full table is just that: one line for each of them.

Below are all 512. Where one of our pictures lands, the small picture is in full ink, and the number under it says how many landed there.
"""),
code("""
draw_whole_table(digit=3);
"""),
md("""
This is everything there is to know about a 3 of nine pixels, and it is a sheet of counts. 183 pictures land on 41 of the 512. The most common one turns up 22 times. The other 471 lines are empty, and the table cannot say whether those pictures are impossible 3s or 3s that nobody happened to write.

Two things to take from it. A picture of nine pixels is too small to read: you would not know these were 3s. And even this table is mostly empty.

Now go back up. One more pixel, and the sheet is twice as large. The real pictures have 64 pixels, not 9. That is this sheet doubled 55 times: 36 million billion sheets like this one, for a picture that is still only black and white.

Colour makes it worse, and faster. Here is the number of lines in the full table for a few kinds of picture. "8 colours" means red, green and blue each switched on or off. "Full colour" is what a screen shows: 16.7 million colours for every pixel.

| Picture | Each pixel can be | Lines in the full table |
|---|---|---|
| 3 by 3 | black or white | 512 (the sheet above) |
| 2 by 2 | one of 8 colours | 4,096 |
| 3 by 3 | one of 8 colours | 134 million |
| 8 by 8 (our digits) | black or white | 18 billion billion |
| 9 by 9 | black or white | 2.4 million billion billion |
| 3 by 3 | full colour | a number with 66 digits |
| 9 by 9 | full colour | a number with 586 digits |

Only the first two rows could be drawn on a screen. A photograph from a phone has millions of pixels in full colour.

You can still run the table as far as it goes. The machine below draws a new 3, pixel by pixel. **look_back** is how many of the pixels before it each pixel may depend on. At 0 every pixel is drawn by itself, which needs only 64 numbers. At 63 it is the full chain.
"""),
form("""
#@title The machine draws a digit { run: "auto" }
digit = 3  #@param {type:"slider", min:0, max:9, step:1}
look_back = 0  #@param {type:"slider", min:0, max:63, step:1}
roll_again = 1  #@param {type:"slider", min:1, max:20, step:1}

draw_made_up(digit, look_back, roll_again);
"""),
md("""
Go up slowly: 0, 2, 8, 16, 24, 40, 63.

- **0.** Ink in the right places, but every pixel on its own. Ragged 3s with holes and stray dots.
- **8 to 16.** A row is 8 pixels, so now a pixel can see the one above it. The strokes hold together.
- **24 and more.** Red frames appear. The machine has started handing back pictures it was given.
- **63.** The full chain, and every single picture is a copy.

This is Part B's machine with four words back. A table that large, filled from 183 pictures, knows 183 pictures and nothing else.

So nobody can learn a picture by counting everything. Every learner has to put something much smaller in place of the full table, and that means deciding what to leave out. The rest of this notebook is two ways of deciding.
"""),
md("""
## 3. You decide what matters

How do you tell a 0 from a 1? You might say: a 0 has a hole in it. That is an idea about what matters. To give it to a machine, turn it into a number that can be measured on any picture.

A picture is 8 rows of 8 pixels. Each pixel is a number from 0 (paper) to 1 (full ink). Here are two measurements, written out. This is the only code in this notebook you need to read.
"""),
code("""
from seminarlab.lab3 import digits

def ink_in_the_top_half(picture):
    return picture[:4].sum()                      # add up the first four rows

def left_and_right_alike(picture):
    mirrored = picture[:, ::-1]                   # the picture, flipped left to right
    return -abs(picture - mirrored).sum()         # 0 if both sides match, more negative the less they do

a_zero, a_one = digits.of(0)[0], digits.of(1)[0]
for name, picture in (("a 0", a_zero), ("a 1", a_one)):
    print(f"{name}:  ink in the top half {ink_in_the_top_half(picture):5.1f}    "
          f"left and right alike {left_and_right_alike(picture):6.1f}    "
          f"paper closed in by ink {measures.closed_in(picture)}")
"""),
md("""
The third number is the hole: how many paper pixels are closed in by ink, so that you cannot reach them from the edge without crossing a stroke. The 0 has 8 of them. The 1 has none.

Now the simplest model there is. One measurement and one cut: below the cut say one digit, above it say the other. In the picture every digit stands at its own value, like the people in Part A.
"""),
form(f"""
#@title Two digits, one measurement {{ run: "auto" }}
measurement = "paper closed in by ink"  #@param {MENU[:-len(', "my own measurement"]')] + ']'}
digit_a = 0  #@param {{type:"slider", min:0, max:9, step:1}}
digit_b = 1  #@param {{type:"slider", min:0, max:9, step:1}}

draw_line_up(measurement, digit_a, digit_b);
"""),
md("""
Two humps, far apart, and a cut between them. Part A said that humps come from kinds of things. Here you chose a measurement that pulls the two kinds apart, and the rule gets every new picture right.

It is also a rule you can say aloud: *if ink closes in more than one pixel of paper, it is a 0.* Anyone can check it, argue with it, and see why it fails when it fails.

**Try this.**

- Keep 0 against 1 and change the measurement to `ink in total`. The humps fall on top of each other. A 0 and a 1 use about the same amount of ink.
- Go back to `paper closed in by ink` and set the digits to 3 and 8. An 8 has two holes, but the pictures are small, and in about one 8 out of four the holes have filled with ink. Now try `ink in the middle`.
- 4 against 9 is the hard one. Find the best measurement you can. Nothing on the list gets above 90%.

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
With three measurements from this list nobody gets above 60%. And look how close the ten best are to each other. We come back to that in section 7.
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
And here is what "its own measurements" looks like. On the left, the two best hand-made measurements. On the right, a network with two hidden units. Both describe a picture with two numbers, so both can be drawn as a map.
"""),
code("""
draw_both_maps(("ink in the top right corner", "paper closed in by ink"));
"""),
md("""
Both get fewer than half right. But look at what each did with its two numbers. The hand-made map leaves most digits in one heap along the bottom. The network pushed the 4s into one corner, the 7s into another and the 6s into a third. Nobody told it to group them. Sorting the pictures by kind is simply what makes fewer mistakes.

**A fair warning.** These digits are easy. The next cell skips the hidden layer and gives the model one weight for every pixel and digit.
"""),
code("""
print(f"One weight per pixel, no hidden layer: {cultures.weigh_the_pixels():.0%} of the new pictures right")
"""),
md("""
That is as good as the network, even a little better. So the hidden layer is not what wins here. What wins is giving up on choosing by hand, and letting the weights be learned from 1,200 examples. The hidden layer is in this notebook because it lets us ask the next question: when a machine has to describe a picture in a few numbers of its own, what does it pick?
"""),
md("""
## 6. Open the box

Set the slider in section 5 to 8 and look at the squares again. Try to name them, the way you could name `ink in the top half`.

You cannot. A unit likes ink in one spot, dislikes it two pixels further on, and has a view on forty other pixels as well. Its five favourite pictures help a little: one unit clearly cares about 0s, another about 1s. But others like a 2, a 3 and a 1 at once, and no word fits that.

Count the numbers each side learned. Your three measurements with their weights: 40 numbers. The network with eight hidden units: 610. Both are nothing next to the eighteen billion billion of section 2. Each has thrown almost all of the table away. They differ in who decided what to keep.

This is the price. Your rule from section 3 fits in one sentence and gets one pair of digits right. The network gets all ten right 96% of the time, and what it has to say for itself is 8 × 64 weights.
"""),
md("""
## 7. Train it again

The network starts from random weights. **start** picks a different random start. Same network, same pictures, same rule.
"""),
form("""
#@title Same network, another start { run: "auto" }
start = 1  #@param {type:"slider", min:1, max:10, step:1}

draw_hidden(cultures.by_network(8, start));
print("Right on new pictures, for starts 1 to 10:  " + "  ".join(f"{cultures.by_network(8, s).on_new:.0%}" for s in range(1, 11)))
"""),
md("""
The score hardly moves: between 95% and 97% for all ten starts. The squares are different every time. Unit 1 of one run has nothing to do with unit 1 of the next. Ten networks, ten different sets of measurements, one result.

So if you did manage to read a story off the squares, which run's story would be the true one?

Breiman has a name for this, from a Japanese film in which four witnesses tell four different stories of the same event:

> "What I call the Rashomon Effect is that there is often a multitude of different descriptions [equations f(x)] in a class of functions giving about the same minimum error rate."
>
> — Breiman, *Statistical Modeling: The Two Cultures*, section 8

He had tried it on a network himself:

> "I once ran a small neural net 100 times on simple three-dimensional data reselecting the initial weights to be small and random on each run. I found 32 distinct minima, each of which gave a different picture, and having about equal test set error."

But the simple, readable models do not escape. Scroll back to the ten best sets of three in section 4. They are within a few points of each other. One says the hole matters. Another does not use the hole at all and says the top right corner matters. Breiman's own example is of that kind, and his comment on it is:

> "Which one is better? The problem is that each one tells a different story about which variables are important."
"""),
md("""
## For the room

Breiman's paper opens like this:

> "There are two cultures in the use of statistical modeling to reach conclusions from data. One assumes that the data are generated by a given stochastic data model. The other uses algorithmic models and treats the data mechanism as unknown."

Sections 3 and 4 were the first culture, in miniature: a person says what the world is like inside, and the data only fills in a few numbers. Section 5 was the second: nobody says anything about the inside, and the machine is judged by one thing, how well it predicts new cases. In 2001 Breiman reckoned that 98% of statisticians belonged to the first.

One caution. Breiman does not talk about a machine "finding its own measurements". For him the network is a black box that predicts well, and that is all he needs from it. Reading the hidden layer as a description the machine has learned is a later way of talking, and in this notebook it is ours.

What you saw in sections 5 and 6 he calls a dilemma:

> "Accuracy generally requires more complex prediction methods. Simple and interpretable functions do not make the most accurate predictors."
>
> — section 9.4

And he reports how it is usually settled:

> "My biostatistician friends tell me, 'Doctors can interpret logistic regression.' There is no way they can interpret a black box containing fifty trees hooked together. In a choice between accuracy and interpretability, they'll go for interpretability."
>
> — section 11

**For the room.** A machine reads your scan. One version gets 83 cases in 100 right and can say why, in a sentence a doctor can check. The other gets 96 right and can show you 512 weights. Which one do you want? And does your answer change after section 7, where the first kind of machine also told ten different stories?
"""),
    ]
