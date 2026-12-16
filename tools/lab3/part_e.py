from tools.nb import code, form, md, setup

ADVICE = '["(decide first)", "give her the drug", "do not give it", "the records cannot say"]'
GUESS = '["(guess first)", "the drug helps", "the drug harms", "the drug does nothing"]'


def cells():
    return [
md("""
# Part E — What can data never tell it?

Part D ended on a promise with a condition. A machine with limited capacity and enough examples can be trusted on new cases, as long as the new cases come from the same world as the old ones.

This notebook is about the question that breaks the condition: *what happens if I change something?* The moment you act on the world, it is no longer the world your data came from.
"""),
setup(),
md("""
## 1. The records

A hospital has a new drug. For a year some patients got it and some did not, and the hospital wrote down two things about each patient: did they get the drug, and did they recover. Everything here is made up, so that we can look behind it later.

Each figure below is one patient in a hundred. Green means recovered.
"""),
code("""
from seminarlab.lab3 import causes
from seminarlab.lab3.causeplots import draw_hospital, draw_records, draw_first_diagram, draw_diagrams, draw_dial, draw_mystery

draw_hospital();
"""),
md("""
A machine learns from these records, the way the machines of Part D did. What it learns is simple: *with the drug, 50% recover. Without it, 70%.*

And it passes Part D's test. Next year's patients come to the same hospital, the same doctors treat them, and the machine's numbers hold: those who get the drug recover half of the time, the others seven times in ten. As a prediction it is right.

Here is the picture of the world those two numbers suggest. Pearl's tool for saying how a world works is a drawing like this one. Every box is something that differs from patient to patient. An arrow from one box to another says: change the first, and the second changes with it. The records hold two things, so there are two boxes, and it is hard not to draw the arrow.
"""),
code("""
draw_first_diagram();
"""),
md("""
Now a different question. A new patient arrives and you are her doctor. **Should she get the drug?**
"""),
form(f"""
#@title What do you do? {{ run: "auto" }}
my_advice = "(decide first)"  #@param {ADVICE}

if my_advice == "(decide first)":
    print("Decide, then pick your answer in the menu.")
else:
    draw_records(severity=True);
"""),
md("""
*(Decide before you read on.)*

---

There were two hospitals all along, the North and the South. Their records are the same, figure for figure: 50% with the drug, 70% without. What the records leave out is how ill a patient was on arrival. The picture puts that back in, with the mild cases above the line and the severe ones below.

- **In the North** the doctors gave the drug to half of the mild cases and half of the severe ones. Compare like with like: among the mild, fewer recover with the drug. Among the severe, also fewer. The drug harms.
- **In the South** the doctors gave the drug mostly to the severe cases, as a careful doctor would. Compare like with like again: among the mild, more recover with the drug. Among the severe, also more. The drug helps. It only looks bad because the people who got it were the ones in most danger.

So the right answer was the last one. The records cannot say. Two worlds, one where the drug harms and one where it helps, wrote exactly the same records. More patients would not have helped: ten times as many would give the same two numbers.

### The diagram, with the illness put in

The diagram before your decision had two boxes, because the records had two columns. The illness was missing from it, as it was missing from the records. Put it in and the one diagram becomes two different ones.
"""),
code("""
draw_diagrams();
"""),
md("""
Both hospitals get a new arrow from the illness to recovery: the severe cases recover less often, drug or no drug. Both keep the arrow from the drug to recovery. In the North it is the arrow you drew at the start, and it harms. In the South it points the same way and does the opposite: it helps.

The South has one arrow more, from the illness to the drug. That is the doctors choosing whom to treat. It opens a second road from the drug to recovery, a road that runs backwards through the illness: patients who got the drug were more often severely ill, and the severely ill recover less often. The records add up both roads and cannot say how much came down each.

Notice also the dashed box. How ill a patient was is not in the records. A diagram can hold things the data left out, and that is the point of it: the diagram is what you know about the world besides the data.
"""),
md("""
## 2. Doing

There is a way to tell the two hospitals apart, and it is not to look harder. It is to do something.

Take the decision away from the doctors. For the next patients a coin decides who gets the drug. Now the severe cases are spread evenly over both groups, and whatever difference shows up is the drug's own doing.

In the diagram, doing is an eraser. Whoever sets the drug by a coin has cut every arrow that used to point into the drug. Only the arrows out of it are left.
"""),
code("""
draw_diagrams(by_coin=True);
"""),
md("""
After the cut the two diagrams have the same shape. The road through the illness is closed, and the only way from the drug to recovery is the drug's own arrow. Here is what comes down it.
"""),
code("""
draw_records(severity=True, by_coin=True);

for hospital in (causes.NORTH, causes.SOUTH):
    print(f"{hospital.name}:  " + causes.read_out(hospital.experiment()))
"""),
md("""
In the North the coin changes nothing: 50% against 70%, as in the records. The doctors there were already giving the drug like a coin. In the South the numbers turn around: 65% recover with the drug, 55% without.

That is the difference between **seeing** and **doing**. The records answer: *of the patients who got the drug, how many recovered?* The doctor asked: *if I give this patient the drug, will she recover?* The two sound alike. They are different questions, and only the first is in the data.

How far apart can they be? Below is the South hospital with a dial for its doctors. In the middle they give the drug to half of everybody. To the right they lean towards the severe cases, to the left towards the mild ones. In the diagram, the dial is the arrow from the illness to the drug: how strong it is, and which way it pushes. The drug stays the same drug.
"""),
form("""
#@title The doctors' habit { run: "auto" }
lean_towards_the_severe = 60  #@param {type:"slider", min:-100, max:100, step:10}

draw_dial(lean_towards_the_severe);
print("The records:      " + causes.read_out(causes.with_habit(causes.SOUTH, lean_towards_the_severe).records()))
print("An experiment:    " + causes.read_out(causes.SOUTH.experiment()))
"""),
md("""
Move the dial from one end to the other.

- **At 60** you have the South hospital as it was. The records show the drug 20 points behind. It is 10 points ahead.
- **At 20** the records show no difference at all. A drug that helps looks like a drug that does nothing.
- **At 0** the records are right. The doctors give the drug like a coin, and seeing agrees with doing.
- **At −60** the doctors save the drug for the mild cases, and it looks four times as good as it is.

The red line never moves. The drug does one thing, and the records can be made to say almost anything about it. And notice what you cannot do from the records alone: find out where the dial stands.
"""),
md("""
## 3. Game: five hospitals

Five more hospitals, each with its own drug and its own doctors. For each one you get the records first. Say what you think the drug does. Then the experiment is run.
"""),
form(f"""
#@title Which is it? {{ run: "auto" }}
hospital = 1  #@param {{type:"slider", min:1, max:5, step:1}}
my_guess = "(guess first)"  #@param {GUESS}

guessed = my_guess != "(guess first)"
draw_mystery(hospital, experiment=guessed);
print("The records:      " + causes.read_out(causes.mystery(hospital).records()))
if guessed:
    print("An experiment:    " + causes.read_out(causes.mystery(hospital).experiment()))
    print(causes.verdict(hospital, my_guess))
else:
    print("Guess what the drug does, then pick it in the menu. Set the menu back to (guess first) before you change hospital.")
"""),
md("""
Play all five and keep count of how often the records were right.

Once. In hospital 3 the records told the truth. In the other four they did not: a drug that helps looked harmful, a drug that does nothing looked good, a drug that harms looked good, and a drug that helps looked like nothing.

The trouble is not that records are always wrong. The trouble is that hospital 3 looks no different from the others until somebody runs the experiment. Nothing in the data says which kind of data it is.
"""),
md("""
## 4. Pearl's ladder

Judea Pearl sorts questions into three levels, and calls it a ladder.

| | Level | The question | In the hospital |
|---|---|---|---|
| 1 | **Seeing** (association) | What is? | Of those who got the drug, how many recovered? |
| 2 | **Doing** (intervention) | What if I do it? | If I give her the drug, will she recover? |
| 3 | **Imagining** (counterfactuals) | What if I had done otherwise? | She got the drug and died. Would she have lived without it? |

Every machine in Labs 2 and 3 lives on the first level. The network of Part C sees pictures and labels. Shannon's machine sees which letter follows which. Lab 2's machine that learned the dot in the corner had seen the dot and the letter A together, and that was all it had. Pearl on the second level:

> "The second level, Intervention, ranks higher than Association because it involves not just seeing what is but changing what we see."
>
> — Pearl, *The Seven Tools of Causal Inference*, section "The Three-Level Causal Hierarchy"

And on whether more data would help:

> "Interventional expressions cannot be inferred from passive observations alone, regardless of how big the data."
>
> — the same section

The third level is out of reach even for the experiment. The coin told us what the drug does to patients on the whole. It cannot tell us about the one woman who took it and died, because nobody can go back and not give it to her:

> "No counterfactual question involving retrospection can be answered from purely interventional information, as with that acquired from controlled experiments; we cannot re-run an experiment on human subjects who were treated with a drug and see how they might behave had they not been given the drug."

What gets you up the ladder, for Pearl, is not more data. It is a model of how the world works, and the diagrams of section 1 are such models: in our case the knowledge that the illness acts both on who gets the drug and on who recovers. With that diagram, and the illness written into the records, the South hospital's own records give the right answer. You saw it in section 1, when you compared like with like. The model came from you. It was not in the data.
"""),
md("""
## For the room

Pearl expects an objection: surely a learning machine that is tested on new cases, as in Part D, is doing more than fitting a curve. His answer is in a footnote:

> "As long as our system optimizes some property of the observed data, however noble or sophisticated, while making no reference to the world outside the data, we are back to level-1 of the hierarchy, with all the limitations this level entails."
>
> — the same section, footnote b

Two cautions, as always. Pearl does not say prediction is worthless: a machine on the first level can be right about next year's patients, as ours was. And the experiment is not always open to you. Nobody may toss a coin to decide who smokes.

**For the room.** A language model has read more text than any person could, and all of it is on the first level: what was written, never what would have happened. Some of that text describes experiments, and some of it says what causes what. Does reading about doing get a machine onto the second level? Or is it still seeing, only now it sees what people wrote about doing?
"""),
    ]
