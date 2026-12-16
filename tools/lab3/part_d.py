from tools.nb import code, form, md, setup

BET = '["(place your bet)", "the straight line", "the bent line", "the memoriser"]'
TWO = '["blue", "orange"]'


def cells():
    return [
md("""
# Part D — Can we trust what it learned?

Every score in Part C was counted on pictures the machine had never seen. This notebook is about why. A machine can be right about every example it was given and still be wrong about the next one. So when is a good score a reason to trust it?

To make the question matter, the examples here are mushrooms. Some are poisonous.
"""),
setup(),
md("""
## 1. Three machines and sixty mushrooms

You go into the woods and pick 60 mushrooms. Of each one you write down two things: how wide the cap is and how tall the stem is. An expert tells you which ones are poisonous. The mushrooms are made up, and so is the wood, but it behaves like a real one in two ways. There is a rule behind which mushrooms are poisonous, and nobody tells it to you. And about one mushroom in eight breaks the rule.

Three machines learn from your 60 mushrooms.

- **The straight line** may draw one straight line across the map. Poisonous on one side, edible on the other. That is all Lab 2's perceptron could do.
- **The bent line** may draw one line too, but it is allowed to bend it.
- **The memoriser** draws nothing. It keeps all 60 mushrooms. Shown a new one, it finds the most similar one it has kept and says the same.

Here is what each of them made of your mushrooms. The red ground is where a machine says "poisonous". A ring marks a mushroom it gets wrong.
"""),
code("""
from seminarlab.lab3 import trust
from seminarlab.lab3.trustplots import draw_machines, draw_gap, draw_split

draw_machines("seen");
"""),
md("""
The straight line gets 80% of your mushrooms right. The bent line gets 87%. The memoriser gets every single one: 100%.

### What all three did

None of the machines knows the wood. What each would like is to make as few mistakes as possible on every mushroom in the wood, the ones nobody has picked yet included. Vapnik calls that share of mistakes the **risk**. Nobody can count it. The wood is not in your basket.

What a machine can count is its mistakes on the 60 mushrooms it has. That is the **empirical risk**: the risk as far as experience goes. So each machine does the one thing open to it. Out of everything it is able to draw, it takes what does best on the 60.

> "The principle is to approximate the function Q(z, α0) which minimizes risk (6) by the function Q(z, αℓ) which minimizes empirical risk (8). This principle is called the empirical risk minimization induction principle (ERM principle)."
>
> — Vapnik, *An Overview of Statistical Learning Theory*, section I-D

Read the first function as the best line for the whole wood, and the second as the best line for your basket. (6) and (8) are the numbers of two formulas in the paper.

It sounds like the only sensible thing to do, and nearly every learning machine does it, Lab 2's perceptron and Part C's network included. Vapnik's question is when it works. When is the best line for the basket also a good line for the wood? The rest of this notebook is that question.

## 2. Game: place your bet

Tomorrow you pick new mushrooms in the same wood, and you will eat what the machine calls edible. Which machine do you take with you?

Decide before you look. Then pick your machine in the menu.
"""),
form(f"""
#@title Place your bet {{ run: "auto" }}
my_bet = "(place your bet)"  #@param {BET}

if my_bet == "(place your bet)":
    print("Pick a machine in the menu first.")
else:
    draw_machines("new");
    print(trust.verdict(my_bet))
"""),
md("""
*(Stop here until you have placed your bet above!)*

---

On 2,000 new mushrooms the order turns around. The memoriser, perfect yesterday, is now the worst of the three: 75%. The bent line is the best, with 83%.

Look at the memoriser's map. It has small islands, most of them built around a single mushroom that broke the rule. That mushroom was an accident. The memoriser could not know that, so it learned the accident as if it were the wood. The straight line has the opposite trouble. It is too stiff to follow the real rule, and it makes the same mistakes on old and new mushrooms alike.

So the score on the examples a machine learned from tells you little by itself. The memoriser brought its empirical risk down to zero, and it was the worst machine.
"""),
md("""
## 3. A wood with no rule

Here is a way to see what that 100% was worth. Take the same kind of walk in a wood where there is nothing to learn: a coin decides which mushrooms are poisonous.
"""),
code("""
draw_machines("seen", by_coin=True);

new = trust.new_mushrooms(by_coin=True)
for machine in trust.the_three(by_coin=True):
    print(f"{machine.name:<18} right on the 60 it learned from: {machine.on_seen:4.0%}     on new ones: {machine.right(new):4.0%}")
"""),
md("""
On new mushrooms all three are at about 50%, which is a coin. Nothing else was possible.

But look at the first column. The two lines could do little with the coin's mushrooms: 57% and 62%. Their poor score is honest. It says there was not much to find. The memoriser scores 100% again, on nonsense.

A machine that can fit anything will fit nonsense as well as sense. So when it fits, you have learned nothing about the wood.
"""),
md("""
## 4. Game: three dots against four

How much can a machine fit? There is a way to count it, and it is a game against the machine.

You colour some dots, each one blue or orange, any way you like. The straight line then tries to put all the blue on one side and all the orange on the other. You win if you find a colouring it cannot do.

Start with 3 dots (ignore `dot_4` while using 3 dots). Then try 4.
"""),
form(f"""
#@title Colour the dots {{ run: "auto" }}
how_many_dots = 3  #@param [3, 4] {{type:"raw"}}
dot_1 = "blue"  #@param {TWO}
dot_2 = "orange"  #@param {TWO}
dot_3 = "orange"  #@param {TWO}
dot_4 = "blue"  #@param {TWO}

colours = tuple(("blue", "orange").index(c) for c in (dot_1, dot_2, dot_3, dot_4))
draw_split(how_many_dots, colours);
can, ways = trust.colourings_it_can_do(trust.dots(how_many_dots))
print(f"{{how_many_dots}} dots can be coloured in {{ways}} ways. The straight line can do {{can}} of them.")
"""),
md("""
With 3 dots you cannot win. There are 8 ways to colour them and the line does all 8. With 4 dots you can: colour opposite corners alike. It is the XOR of Lab 2, and it is one of 2 colourings out of 16 that no straight line can do.

That number, 3, is how much a straight line can fit: the most dots it can colour in every possible way. Vapnik's name for it is the VC dimension of the machine:

> "The VC-dimension of a set of indicator functions Q(z, α), α ∈ Λ, is the maximum number h of vectors z1, ···, zh which can be separated in all 2^h possible ways using functions of this set (*shattered* by this set of functions)."
>
> — section III-B

Read "set of indicator functions" as "all the lines this machine could draw", and "vectors" as "dots".

Now the memoriser. Give it any number of dots in any colouring and it gets them all right, because it just keeps them. There is no number at which you win. Its capacity has no limit, and that is exactly why its 100% meant nothing in the wood with no rule.
"""),
md("""
## 5. Capacity against examples

A straight line that fits 3 dots has told you nothing: it can fit any 3 dots. A straight line that fits 60 mushrooms has told you something, because most ways of colouring 60 mushrooms are out of its reach.

So what counts is the two numbers together: how much the machine can fit, and how many examples it was given. The picture shows the three machines again, with more and more mushrooms to learn from. The dashed line is the score on the mushrooms a machine learned from. The red line is the score on new ones. The shaded part between them is how far the first score misleads you.
"""),
code("""
draw_gap();
"""),
md("""
For the two lines the gap closes. With a few hundred mushrooms the score on the ones they learned from is a fair guide to new ones. The straight line settles at 77% on new mushrooms because it is too stiff for this wood. The bent line keeps climbing and is at 85% by 1,280 mushrooms. The best anybody could do is 88%, in a wood where one mushroom in eight breaks the rule.

For the memoriser the gap never closes. It stays at 100% on what it has seen, whatever happens on new mushrooms.

This is what Vapnik's theory says, with the mathematics taken out. The score on new cases can be worse than the score on the examples by a margin, and the margin depends on the capacity of the machine set against the number of examples. He calls that margin the confidence interval.
"""),
md("""
## For the room

Vapnik on what you saw in section 2:

> "If it happens that at the stage of designing the network one constructs a network too complex (for the given amount of training data), the confidence interval Ω(ℓ/h*) will be large. In this case, even if one could minimize the empirical risk down to zero, the amount of errors on the test set could be big. This case is called *overfitting*."
>
> — section V-E

ℓ is the number of examples and h* the capacity of the network. "Empirical risk down to zero" is the memoriser's 100%.

And on what kind of thing capacity is:

> "According to this model, the generalization ability of learning machines depends on capacity concepts which are more sophisticated than merely the dimensionality of the space or the number of free parameters of the loss function"
>
> — section VI

Two cautions. Vapnik's theory is a guarantee for the worst case, and it promises nothing about any one machine on any one day. And everything in this notebook assumed that tomorrow's mushrooms come from the same wood as today's. That is Part A's assumption, and Part E is about what happens without it.

**For the room.** Today's large networks are able to fit nonsense: given pictures with labels handed out at random, they can learn every one by heart, like the memoriser. By section 3 their score on their own examples should mean nothing. Yet on real data they do well on new cases. Is that a failure of the theory, a sign that capacity is not the right thing to count, or luck that will run out?
"""),
    ]
