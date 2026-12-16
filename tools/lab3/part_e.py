from tools.nb import code, form, md, setup

ADVICE = '["(decide first)", "give her the drug", "do not give it", "the records cannot say"]'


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
from seminarlab.lab3.causeplots import draw_hospital, draw_records, draw_first_diagram, draw_diagrams, draw_dial, draw_fates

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

Why 65%, when the records said 50%? No patient responds to the drug any differently. In the South, 90% of the mild cases recover with it and 40% of the severe ones, before the coin and after. What the coin changed is who is in the group that gets it.

| The South hospital | Who got the drug | Recovered with the drug |
|---|---|---|
| The records: the doctors choose | 20% mild, 80% severe | 0.2 × 90% + 0.8 × 40% = **50%** |
| The experiment: a coin chooses | 50% mild, 50% severe | 0.5 × 90% + 0.5 × 40% = **65%** |

The doctors had filled the drug group with severe cases, who recover less often whatever they are given. The coin fills it with the hospital's ordinary mix. The group without the drug moves the other way, from 70% to 55%, for the same reason.

Notice also whom the coin was tossed for: the next patients, not the ones already in the records. Nothing is done to the past. Doing is a question about patients like these, arriving in the same proportions, when we choose the treatment ourselves.

That is the difference between **seeing** and **doing**. The records answer: *of the patients who got the drug, how many recovered?* The doctor asked: *if I give this patient the drug, will she recover?* The two sound alike. They are different questions, and only the first is in the data.

### Doing without the coin

Pearl writes the two questions differently. Seeing is `P(recovers | drug)`: among those who got the drug, the share who recover. Doing is `P(recovers | do(drug))`: the share who recover if we give the drug, whatever the doctors would have done.

> "At the Intervention layer, we deal with sentences of the type P(y|do(x), z) that denote “The probability of event Y = y, given that we intervene and set the value of X to x and subsequently observe event Z = z."
>
> — Pearl, *The Seven Tools of Causal Inference*, section "The Three-Level Causal Hierarchy"

The coin is one way to get a `do`. The diagram offers another, with no experiment at all, from the records that are already there. It is the arithmetic of the table above, done on purpose. It says the trouble comes down one road, the one through the illness. So close that road by hand: compare the mild only with the mild and the severe only with the severe, and then put the two back together in the mix the whole hospital has. For that the illness has to be in the records. Suppose the South wrote it down after all.
"""),
code("""
records = causes.SOUTH.with_illness()                    # the South's records, with the illness written in
for row in records:
    print(f"{row.illness:<7} {row.share:.0%} of all patients     recovered with the drug: {row.with_drug:.0%}     without: {row.without:.0%}")

with_drug = sum(row.share * row.with_drug for row in records)       # like with like, then the hospital's own mix
without   = sum(row.share * row.without for row in records)
print()
print(f"P(recovers | do(drug))    = {with_drug:.0%}")
print(f"P(recovers | do(no drug)) = {without:.0%}")
"""),
md("""
65% and 55%. That is what the coin found, and nobody tossed a coin. It takes two things on trust that the data cannot check: that the diagram is right, and that the next mild and severe patients will respond as the old ones did. The records alone said 50% and 70%. The same records, read with the diagram, say what the drug does.

This is the simplest case of what Pearl calls the do-calculus: rules that turn a question about doing into a sum over things seen, when the diagram allows it. It does not always allow it. And it is only as good as the diagram. Leave out a box that matters, or forget to record it, and the sum comes out wrong with nothing to warn you. The coin needs no diagram.

How far apart can seeing and doing be? Below is the South hospital with a dial for its doctors. In the middle they give the drug to half of everybody. To the right they lean towards the severe cases, to the left towards the mild ones. In the diagram, the dial is the arrow from the illness to the drug: how strong it is, and which way it pushes. The drug stays the same drug.
"""),
form("""
#@title The doctors' habit { run: "auto" }
lean_towards_the_severe = 60  #@param {type:"slider", min:-100, max:100, step:10}

draw_dial(lean_towards_the_severe);
doctors = causes.with_habit(causes.SOUTH, lean_towards_the_severe)
print("The records:                      " + causes.read_out(doctors.records()))
if abs(lean_towards_the_severe) < 100:
    print("The records, with the diagram:    " + causes.read_out(doctors.adjusted()))
else:
    print("The records, with the diagram:    cannot be worked out. One kind of patient never got the drug, or always did.")
print("An experiment:                    " + causes.read_out(causes.SOUTH.experiment()))
"""),
md("""
Move the dial from one end to the other.

- **At 60** you have the South hospital as it was. The records show the drug 20 points behind. It is 10 points ahead.
- **At 20** the records show no difference at all. A drug that helps looks like a drug that does nothing.
- **At 0** the records are right. The doctors give the drug like a coin, and seeing agrees with doing.
- **At −60** the doctors save the drug for the mild cases, and it looks four times as good as it is.
- **At 100 or −100** the green line has to stop. If no mild patient ever got the drug, there is no like to compare with like.

The red line never moves. The drug does one thing, and the records can be made to say almost anything about it. The green dashes lie on the red line all the way: the records adjusted with the diagram, as in the cell above. And notice what you cannot do from the two-column records alone: find out where the dial stands.
"""),
md("""
## 3. Imagining

A patient in the South got the drug and did not recover. Her family asks: **would she have recovered without it?**

This is a new kind of question. It is about one person, and about something that did not happen. Every patient has two futures, one with the drug and one without, and we only ever get to see one of them.

So think of four kinds of patient: those who recover either way, those the drug saves, those the drug harms, and those who do not recover either way. The experiment told us that 65% recover with the drug and 55% without. Many different mixes of the four kinds give exactly those two numbers. The slider picks one.

Each patient below is drawn twice, in the same place: on the left as she fares with the drug, on the right as she fares without.
"""),
form("""
#@title How many does the drug harm? { run: "auto" }
harmed_in_100 = 10  #@param {type:"slider", min:0, max:35, step:5}

world = causes.fates(harmed_in_100 / 100)
draw_fates(harmed_in_100);
print("An experiment on these patients:   " + causes.read_out(world.experiment()))
print()
print(f"She got the drug and did not recover. Would she have recovered without it?   In {world.she_would_have_recovered():.0%} of such cases.")
print(f"He got the drug and recovered. Was it the drug?                              In {world.it_was_the_drug():.0%} of such cases.")
"""),
md("""
Move the slider from 0 to 35 and watch the first line of numbers. It does not change. Every one of these worlds gives the same experiment: 65% against 55%.

- **At 0** the drug harms nobody. The woman who did not recover would not have recovered anyway. The answer to her family is no.
- **At 35** the drug saves 45 in a hundred and harms 35. Every patient who took it and did not recover would have recovered without it. The answer is yes.

Between those two the answer runs from 0% to 100%, and the experiment cannot tell you where you are. This is section 1 again, one level up. There, two worlds kept the same records and differed in what the drug does. Here, many worlds show the same experiment and differ in what happened to her.

It is not an idle question. Pearl:

> "For example, in civil court, a defendant is considered responsible for an injury if, but for the defendant’s action, it is more likely than not the injury would not have occurred."
>
> — the same section

"More likely than not" is the slider at 20 or above. A court would have to know where the slider stands, and no trial of the drug can tell it.
"""),
md("""
## 4. Pearl's ladder

Judea Pearl sorts questions into three levels, and calls it a ladder.

| | Level | The question | In the hospital |
|---|---|---|---|
| 1 | **Seeing** (association) | What is? | Of those who got the drug, how many recovered? |
| 2 | **Doing** (intervention) | What if I do it? | If I give her the drug, will she recover? |
| 3 | **Imagining** (counterfactuals) | What if I had done otherwise? | She got the drug and did not recover. Would she have recovered without it? |

Every machine in Labs 2 and 3 lives on the first level. The network of Part C sees pictures and labels. Shannon's machine sees which letter follows which. Lab 2's machine that learned the dot in the corner had seen the dot and the letter A together, and that was all it had. Pearl on the second level:

> "The second level, Intervention, ranks higher than Association because it involves not just seeing what is but changing what we see."
>
> — Pearl, *The Seven Tools of Causal Inference*, section "The Three-Level Causal Hierarchy"

And on whether more data would help:

> "Interventional expressions cannot be inferred from passive observations alone, regardless of how big the data."
>
> — the same section

The third level was section 3. The coin told us what the drug does to patients on the whole. It cannot tell us about the one woman who took it and did not recover, because nobody can go back and not give it to her:

> "No counterfactual question involving retrospection can be answered from purely interventional information, as with that acquired from controlled experiments; we cannot re-run an experiment on human subjects who were treated with a drug and see how they might behave had they not been given the drug."

What gets you up the ladder, for Pearl, is not more data. It is a model of how the world works, and the diagrams of section 1 are such models: in our case the knowledge that the illness acts both on who gets the drug and on who recovers. With that diagram, and the illness written into the records, the South hospital's own records give the right answer. You worked it out in section 2, without a coin. The diagram came from you. It was not in the data.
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
