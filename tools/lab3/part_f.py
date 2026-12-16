from tools.nb import code, form, md, setup


def cells():
    return [
md("""
# Part F — What if the world does not hold still?

Parts A to E built something up. This part is the objection to it.

In Labs 1 and 2 the objection came from Dreyfus. For learning from data it has been raised again, by other people and on other grounds. This notebook follows one recent statement of it: Jobst Landgrebe and Barry Smith, *Why machines will still not rule the world* (2026), a short defence of their book *Why Machines Will Never Rule the World*.

Their thesis is that general artificial intelligence is impossible. Not far off: impossible. This notebook does not settle that. It lets you look at the three pieces their argument is made of, and all three use things you have already built.
"""),
setup(),
md("""
## 1. The objection

Every part of this lab leaned on one assumption. Part A said it first: there is a city, people in it travel in some way, and a sample tells you about the rest. Part D said it at the end: *tomorrow's mushrooms come from the same wood as today's.*

Landgrebe and Smith say that for the things that matter most, this is false. People, societies and living things are what they call complex systems. Such a system does not have one fixed way of behaving that you could sample. It keeps changing, and what it does next depends on everything it did before.

So their objection is not about how fast or how big machines are:

> "The argument is not a claim about computational speed or hardware. It is a claim about the availability of models."
>
> — Landgrebe and Smith, *Why machines will still not rule the world*, section 2

The word they use for a world that holds still enough to learn from is *ergodic*. The next section is their own example of one that is not.
"""),
md("""
## 2. A gamble

Here is a game. You start with 100. Each round a coin is tossed. Heads: your money is multiplied by 1.5. Tails: it is multiplied by 0.6. Would you play?

Work out the average. Half of the time you gain 50%, half of the time you lose 40%. On average that is 5% up, every round. It looks like a good game.

Now play two rounds and win one of them. 100 becomes 150, and 150 becomes 90. You won as often as you lost and you are 10% down.

Below, 60 players play 50 rounds each. Every grey line is one player. The money axis multiplies: each step up is ten times as much.
"""),
code("""
from seminarlab.lab3 import limits, trust
from seminarlab.lab3.limitplots import draw_gamble, draw_wood_later, draw_drift, draw_leak

draw_gamble(rounds=50);
state = limits.after(50)
print(f"The average player has {state.average:,.0f}.   The player in the middle has {state.typical:,.0f}.")
print(f"{state.behind:.0%} of all players have less than the 100 they started with.")
"""),
md("""
Both lines are correct, and they go in opposite directions.

- **The red line** is the average player: add up everybody's money and share it out. It grows 5% a round, as worked out above. After 50 rounds it stands at 1,147.
- **The blue line** is the player in the middle: half of the players have more, half have less. After 50 rounds that player has 7.

76% of all players are behind. The average is high because a very few players are enormously rich, and it is their money that the average shares out.

Now suppose a machine has data on thousands of players for one round each. It learns, correctly, that a round is worth 5% on average. Ask it what will happen to *you* if you keep playing, and it gets the direction wrong.

That is what *non-ergodic* means: what happens across many players at one moment is not what happens to one player over time.

> "Almost every individual trajectory therefore decays toward zero even though the expectation across the ensemble grows."
>
> — section 3

One caution, and the authors give it themselves. This gamble is not out of reach of mathematics. We just computed it exactly, both lines. It only shows that the two kinds of average can part ways. Their claim about people and societies is much stronger, and they say that "the simple example does not generalise to real complex systems".
"""),
md("""
## 3. The wood changes

Back to Part D. Three machines learned from 60 mushrooms to tell the poisonous from the edible: the straight line, the bent line and the memoriser. On new mushrooms from the same wood the bent line was the best, with 83%.

Now let time pass. The wood changes: the rule that makes a mushroom poisonous slides sideways. The machines are not told and learn nothing new. The slider says how far the rule has moved, in centimetres of cap. The dashed line is the rule as it is now.
"""),
form("""
#@title The wood, some time later { run: "auto" }
rule_moved_by_cm = 0  #@param {type:"slider", min:0, max:6, step:0.5}

draw_wood_later(rule_moved_by_cm);
"""),
md("""
- **At 0** this is Part D: 77%, 83% and 75%.
- **At 3** all three machines get 65%. The red ground has not moved. The rule has.
- **At 4** the straight line is the best of the three, with 62%. The machine you would have bet on is no longer the best one.
- **At 6** the memoriser gets 51%. A coin gets 50%.

Here are all three over the whole range.
"""),
code("""
draw_drift();
"""),
md("""
Look at the dotted line at the top. The wood is as learnable as it ever was: somebody who knew the new rule would still get 88%. Nothing became harder. The machines know yesterday's wood very well, and it is no longer there.

And nothing in Part D could have warned you. The bent line passed its test on 2,000 new mushrooms. Those were new mushrooms from the old wood.

> "In this setting the ability of the functional to generalise depends on the assumption that training, test and deployment data are drawn from the same fixed distribution"
>
> — section 3.1

If that assumption fails, the authors go on, "then even a small empirical risk (reflecting excellent training and test performance) provides no guarantee as to future performance". Empirical risk is Part D's word for the mistakes on the mushrooms in the basket.
"""),
md("""
## 4. The test leaks

The second half of the paper is about how machines are tested. Their examples are tests for language models, and those wait for the lab on language. The point itself needs no language at all.

A test is honest when the machine has never seen what is on it. Suppose it is not quite honest. The test has 100 mushrooms, and some of them are mushrooms the machines learned from. The slider says how many.
"""),
form("""
#@title A test of 100 mushrooms { run: "auto" }
leaked = 0  #@param {type:"slider", min:0, max:60, step:1}

draw_leak(leaked);
for name, score in limits.scores_on_test(leaked).items():
    print(f"{name:<18} {score:.0%}")
"""),
md("""
- **At 0** the test is honest and it picks the bent line: 83%, against 77% and 75%.
- **At 39** it picks the memoriser.
- **At 60** the memoriser scores 90% and the bent line 85%.

No machine got any better. The memoriser is as bad on new mushrooms as it was in Part D. Only the test changed, and it now rewards the one thing the memoriser is good at.

It gets worse once people know which test counts. Then machines are built to do well on it, and the leak is no longer an accident. This is known as Goodhart's law, and the paper gives it in its usual form: "a measure which becomes a target ceases to be a good measure".

> "A static benchmark is a fixed sample from a fixed distribution. High performance on such a benchmark shows that a model has achieved low empirical risk with respect to that distribution (equation (3)). It cannot, by construction, show that the model will perform well when the distribution shifts (equation (5))."
>
> — section 5.3

A benchmark is a test that everybody uses. Equation (3) is the empirical risk, and equation (5) says that the wood has changed.
"""),
md("""
## 5. What this shows, and what it does not

Three things, then. Averages over many can be wrong about one. A machine that learned one world is lost when the world moves. And a test can come to measure memory.

Notice what is *not* in the list: that the machines are too small. Part C let a network grow until it fitted the digits, and the authors grant the point in general:

> "The universal approximation theorem therefore does indeed show that representational capacity is not the bottleneck; but it fails to show that the right function can be learned or even specified when it comes to modelling complex systems."
>
> — section 4.1

Now the limits of this notebook. In section 3 the wood changed because we moved a slider. We showed what happens *if* the world changes. The authors claim much more: that for anything like human intelligence it always does, and in ways no model can follow. A slider cannot show that. Nor can it show the opposite.

About the tests, they draw the line themselves:

> "The appropriate conclusion is therefore asymmetric: The audits substantially weaken the empirical case for general intelligence, but they do not by themselves supply an empirical case against its possibility."
>
> — section 6

A leaking test tells you that you do not know how good the machine is. It does not tell you that it is bad.
"""),
md("""
## 6. Other voices

Landgrebe and Smith are not alone, and the others do not all argue in the same way. A line on each:

- **Brian Cantwell Smith**, *The Promise of Artificial Intelligence: Reckoning and Judgment* (2019). Machines reckon, and reckon very well. Judgment is something else, and it needs a stake in the world. Of the six, the nearest to Dreyfus.
- **Ragnar Fjelland**, "Why general artificial intelligence will not be realized" (2020). Takes up Dreyfus directly: computers are not in the world. He agrees with Landgrebe and Smith that general intelligence is out of reach, and not with their conclusion that machines will never rule.
- **Gary Marcus**, "Deep Learning: A Critical Appraisal" (2018). Ten concerns about deep learning, from inside the field. It needs other techniques beside it.
- **Melanie Mitchell**, "Why AI Is Harder Than We Think" (2021). Four fallacies behind the repeated promises, among them taking success at a narrow task for a step towards general intelligence.
- **François Chollet**, "On the Measure of Intelligence" (2019). Skill at a task is not intelligence. What should be measured is how well a system picks up new skills.
- **Iris van Rooij and others**, "Reclaiming AI as a Theoretical Tool for Cognitive Science" (2024). A formal argument, the closest in kind to Landgrebe and Smith: learning human-like cognition from data is a problem too hard to solve in practice.

Dreyfus argued from the body and from being in the world. Landgrebe and Smith argue from mathematics. The conclusion is close; the road is not the same.
"""),
md("""
## For the room

The authors end on two questions, and they give their own answer:

> "Can learning systems acquire models that remain reliable under sustained distributional shift? Can evaluation methods be designed that detect such reliability without themselves becoming targets of optimization? We remain confident that the answer to both of these questions is negative."
>
> — section 6

"Distributional shift" is section 3: the wood changes. "Targets of optimization" is section 4.

**For the room.** You are not ergodic either. You learned what you know from one life, in one world that has since changed, and yet you manage in the new one. Do you manage because you have something no machine can have, as Landgrebe and Smith say? Or because you never stop learning, and a machine that never stopped could do the same?
"""),
    ]
