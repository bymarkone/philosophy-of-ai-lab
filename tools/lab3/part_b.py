from tools.nb import code, form, md, setup


def cells():
    return [
md("""
# Part B — What comes next?

Part A ended by asking which words follow `the` in *Alice's Adventures in Wonderland*. In 1948, Claude Shannon, an engineer at Bell Telephone Laboratories, turned that basic question into a mathematical theory of communication. His view of language is the same picture we saw in Part A: a text is produced one character at a time, where each character is drawn from a distribution that depends on the characters just before it.

To test the idea, Shannon actually sat down with a book and generated fake English by hand using nothing except the book's letter frequencies. In this notebook we'll repeat his experiment, letting Python do the page-flipping for us.
"""),
setup(),
md("""
## 1. Shannon's method

Here is how Shannon described the procedure in his paper:

> "one opens a book at random and selects a letter at random on the page. This letter is recorded. The book is then opened to another page and one reads until this letter is encountered. The succeeding letter is then recorded. Turning to another page this second letter is searched for and the succeeding letter recorded, etc."
>
> — Shannon, *A Mathematical Theory of Communication*, section 3

We'll use *Alice's Adventures in Wonderland*, converted to lowercase with punctuation stripped out so only the 26 letters and spaces remain (the same 27 symbols Shannon used). The cell below implements his procedure directly, and it's the only code in this notebook you need to read closely.
"""),
code("""
import random
from seminarlab.lab3 import texts
from seminarlab.lab3.ngrams import plain, wrap

book = plain(texts.alice())
print(book[:90], "...")
print()

def write_like(book, look_back, length=300):
    out = book[:look_back]                                 # start the way the book starts
    while len(out) < length:
        last = out[len(out) - look_back:]                  # the letters just written
        page = random.randrange(len(book) - look_back)     # open the book anywhere
        spot = book.find(last, page, len(book) - 1)        # read on until those letters turn up
        if spot < 0:
            spot = book.find(last, 0, len(book) - 1)       # reached the last page: start again from the front
        out += book[spot + look_back]                      # write down the letter that comes next
    return out

random.seed(1)
print(wrap(write_like(book, look_back=1)))
"""),
md("""
What comes out obviously isn't English, though it doesn't look like pure gibberish either: the word lengths feel roughly right, vowels and consonants alternate reasonably well, and you can almost pronounce most of it.

Remember that this generator only looks back **one** letter. All it knows is patterns like `q` being followed by `u`, or `t` often being followed by `h`.

Try changing `look_back=1` to `0`, and then to `2`, `3`, and `4`. At `0`, the code ignores what it wrote previously and just picks letters according to how often they appear in the book. Notice at which value of `look_back` recognisable English words start showing up.
"""),
md("""
## 2. Looking further back

Below is the same idea wrapped in sliders so you can explore it faster. **look_back** sets how many previous letters the generator considers, and **roll_again** generates a fresh passage using the same settings.

For `look_back` values of 0, 1, and 2, the cell also prints the original samples Shannon produced by hand in 1948.
"""),
form("""
#@title The machine writes { run: "auto" }
look_back = 0  #@param {type:"slider", min:0, max:10, step:1}
roll_again = 1  #@param {type:"slider", min:1, max:20, step:1}

from seminarlab.lab3.ngrams import read, copied, shannon_wrote, LETTERS, WORDS

machine = read(texts.alice(), look_back)
print(f"Looking back {look_back} letter(s):")
print()
print(wrap(machine.write(420, seed=roll_again)))
if shannon_wrote(LETTERS, look_back):
    print()
    print("Shannon's 1948 sample (by hand):")
    print()
    print(wrap(shannon_wrote(LETTERS, look_back)))
"""),
md("""
Step through **look_back** from 0 upward and try reading each output aloud:

- **0:** Letters appear in their natural English proportions (plenty of `e`s and spaces), just in completely random order.
- **1 and 2:** Starts to sound vaguely like a language, though real words only show up by accident.
- **3 and 4:** Recognisable English words appear regularly, strung together into nonsense.
- **5 and 6:** Short phrases begin to hold together, characters like the Mock Turtle and the Queen show up, and the overall rhythm starts to sound like *Alice*.
- **8 and above:** Entire sentences come out nearly grammatical.

Nothing in the code was told what a word is, what a vowel is, or that `the` is a common English word. All it ever does is check the last few characters and sample whatever tends to follow them in the book.

Even Shannon was struck by how far this simple rule gets:

> "The resemblance to ordinary English text increases quite noticeably at each of the above steps. Note that these samples have reasonably good structure out to about twice the range that is taken into account in their construction."
>
> — section 3

### What the generator expects next

Under the hood, picking the next letter means drawing from a distribution just like in Part A, except there is a different distribution for every possible context. Type a few letters below to see what the model expects to come next (`␣` on the right stands for a space).
"""),
form("""
#@title What comes after...? { run: "auto" }
after = "th"  #@param {type:"string"}

from seminarlab.lab3.ngrams import plain_prefix
from seminarlab.lab3.textplots import draw_next, film_writing, draw_questions

draw_next(read(texts.alice(), len(plain_prefix(after))), after);
"""),
md("""
After `th`, the model strongly favours `e`. Try typing `q` or `alic`, and then compare those with `e` or `s`, where the probability spreads across many options. In some contexts one bar dominates the chart; in others, dozens of letters remain plausible. Keep that contrast in mind for Section 6.

You can also watch the generator write one letter at a time in the animation below. The top line shows what it has written so far, the chart underneath shows its distribution for the next character, and the red bar marks whichever character was randomly sampled (step through a few frames and you'll see it doesn't always pick the tallest bar).
"""),
code("""
film_writing(read(texts.alice(), 3), length=40, seed=3)
"""),
md("""
## 3. Switching from letters to words

Shannon stopped his hand-built letter approximations at three letters, explaining why:

> "It would be interesting if further approximations could be constructed, but the labor involved becomes enormous at the next stage."

Instead of tracking longer sequences of letters, he switched to whole words. In the cell below, the model looks back a chosen number of **words** and samples the next word.
"""),
form("""
#@title The machine writes, word by word { run: "auto" }
words_back = 1  #@param {type:"slider", min:0, max:4, step:1}
roll_again = 1  #@param {type:"slider", min:1, max:20, step:1}

machine = read(texts.alice(), words_back, WORDS)
written = machine.write(90, seed=roll_again)
print(f"Looking back {words_back} word(s):")
print()
print(wrap(written))
print()
print(f"Copied verbatim from the book: {copied(written, texts.alice(), run=40):.0%}")
if shannon_wrote(WORDS, words_back):
    print()
    print("Shannon's 1948 sample (by hand):")
    print()
    print(wrap(shannon_wrote(WORDS, words_back)))
"""),
md("""
Looking back just one word already produces fragments that start out sensibly before drifting off, much like Shannon's famous 1948 sample (*"attack on an English writer that the character of this"*).

Now slide **words_back** up to 2, 3, and 4 while keeping an eye on the copied percentage at the bottom. The prose looks smoother and smoother, until you notice that at 4 words back, the model has mostly stopped generating anything new and is just quoting *Alice* verbatim. Because the book isn't very long, any four-word sequence usually only occurred once, leaving just one possible continuation.

This is the text version of Part A's ten-hump model fitted to 20 people: instead of capturing general patterns of English, the model has memorised *Alice*. Looking further back only genuinely helps if you also have a much larger body of text to learn from.
"""),
md("""
## 4. Trying another language (or your own text)

Nothing in the algorithm knows it's working with English. Feed it a different book and it picks up the patterns of that text instead. Try switching the menu below to Kafka's *Die Verwandlung* in German, or paste a passage of your own between the triple quotes (an essay, song lyrics, or a few pages of prose, as long as it's at least 2,000 characters).
"""),
code("""
my_text = \"\"\"

\"\"\"
"""),
form("""
#@title The machine reads something else { run: "auto" }
book_to_read = "German: Die Verwandlung"  #@param ["English: Alice in Wonderland", "German: Die Verwandlung"]
look_back = 4  #@param {type:"slider", min:0, max:10, step:1}
roll_again = 1  #@param {type:"slider", min:1, max:20, step:1}

source, which = texts.choose(book_to_read, my_text)
written = read(source, look_back).write(420, seed=roll_again)
print(f"Source: {which}")
print()
print(wrap(written))
print()
print(f"Copied verbatim from the source: {copied(written, source, run=20):.0%}")
"""),
md("""
With the exact same few lines of code, it produces text that immediately sounds German, full of `sch` and `ung` clusters and plausible German word lengths, all learned from a single novella.

If you pasted in a short text of your own, try dragging **look_back** upward and watching the copied percentage: a small text gets memorised very quickly.
"""),
md("""
## 5. Game: you against the machine

Shannon also flipped the experiment around: if a simple statistical table can predict the next letter, how well does a human reader do? You can test yourself against the model below.

Both you and the model see the opening of a sentence and guess the next letter; the true letter is revealed after each guess, for 20 rounds. Type a single letter and press Enter (or just press Enter to guess a space).

None of the five sentences come from *Alice*. Choose a **sentence_number** and set how far back the model is allowed to look, then click the **Play** button (or press **Shift+Enter**) to start the game.
"""),
form("""
#@title Guess the next letter
sentence_number = 1  #@param [1, 2, 3, 4, 5] {type:"raw"}
machine_looks_back = 3  #@param {type:"slider", min:0, max:6, step:1}

from seminarlab.lab3.game import play, sentence, with_gaps, without_vowels

play(read(texts.alice(), machine_looks_back), sentence(sentence_number), rounds=20);
"""),
md("""
Try playing twice, once with **machine_looks_back** set to 1 and once at 5.

Notice how you actually went about guessing. You weren't just counting character frequencies from the previous three letters; you were using vocabulary, grammar, and common sense about what a sentence about weather or bread is likely to say next. The model has none of that, only a few recent characters and a lookup table from *Alice*.

What makes the game slightly unsettling is how close it still gets to your score.
"""),
md("""
## 6. Measuring surprise (entropy)

Shannon wanted a single number to capture how predictable a text is. You can understand his measure without writing down the formula.

Suppose I pick a symbol at random and you have to identify it using only yes/no questions. If all 27 symbols are equally likely, you need just under 5 questions on average (cutting 27 in half five times narrows it down to one symbol). That represents text with no pattern at all, where every character comes as a complete surprise.

If you know the character follows `th`, however, you can start by asking "is it an `e`?" and you'll usually finish in a single question. The more predictable the next character is, the fewer questions you need. **That average number of yes/no questions is what Shannon called *entropy*.**

The plot below shows how many questions per letter the model needs at each look-back depth. The grey curve measures its performance on part of *Alice* it already read; the red curve measures it on the final 10% of the book, which we held back.
"""),
code("""
draw_questions(texts.alice());
"""),
md("""
Look at the red curve first (unseen text). Knowing only how frequent each letter is (`look_back = 0`), the model needs roughly 4 questions per letter. Looking back one letter drops that to about 3, and by four letters back it falls below 2. In other words, the preceding few letters already carry most of the information about what comes next.

Shannon arrived at a similar estimate for English as a whole:

> "The redundancy of ordinary English, not considering statistical structure over greater distances than about eight letters, is roughly 50%. This means that when we write English half of what we write is determined by the structure of the language and half is chosen freely."
>
> — section 7

Now notice where the two curves split apart. On text the model already read (grey), looking further back always lowers the number of questions. On new text (red), the curve bottoms out around four letters and then starts climbing **back up**. Beyond that point, looking back eight letters makes the model better at predicting *Alice* specifically, while making it worse at general English. This is the same overfitting pattern we've now seen three times: ten humps on 20 commuters in Part A, copying passages verbatim in Section 3, and now the diverging curves here. We'll study this in detail in Part D.

### Testing redundancy directly

If roughly half of ordinary English is redundant, you ought to be able to delete a good chunk of the letters in a sentence and still make sense of it. Shannon suggested exactly this test:

> "A second method is to delete a certain fraction of the letters from a sample of English text and then let someone attempt to restore them. If they can be restored when 50% are deleted the redundancy must be greater than 50%."
>
> — section 7

Try reading the gapped sentence below aloud to whoever is sitting next to you, then gradually increase **letters_taken_out**.
"""),
form("""
#@title Take letters out { run: "auto" }
sentence_number = 2  #@param [1, 2, 3, 4, 5] {type:"raw"}
letters_taken_out = 30  #@param {type:"slider", min:0, max:90, step:5}

print(with_gaps(sentence(sentence_number), letters_taken_out / 100, seed=sentence_number))
print()
print("With all vowels removed:   ", without_vowels(sentence(sentence_number)))
"""),
md("""
For most readers, the sentence becomes unreadable somewhere around 50% missing letters, which lines up neatly with Shannon's estimate. Notice too how readable the second line stays with all the vowels stripped out: English packs far less surprise into its vowels than its consonants.

Whenever you fill in a gap, you're doing roughly what the model does: narrowing down a distribution over which letters could plausibly fit in that spot.
"""),
md("""
## For the room

Here is the second paragraph of Shannon's paper:

> "The fundamental problem of communication is that of reproducing at one point either exactly or approximately a message selected at another point. Frequently the messages have meaning; that is they refer to or are correlated according to some system with certain physical or conceptual entities. These semantic aspects of communication are irrelevant to the engineering problem. The significant aspect is that the actual message is one selected from a set of possible messages."
>
> — Shannon, *A Mathematical Theory of Communication*, introduction

Shannon deliberately set meaning aside in order to build an engineering theory of telephone lines and noisy channels. Everything we built in this notebook stays on his side of that boundary: the code can generate *Alice*-like passages without having the faintest idea what a rabbit or a queen is.

Modern large language models are still playing the same next-token prediction game from Section 5, with three major differences: they look back across thousands of words instead of four, they are trained on huge collections of text rather than a single book, and instead of storing a giant lookup table of counts, they use a neural network (like the one in Lab 2) that has to compress all those patterns into its weights. We'll build up to that in Lab 4.

For discussion: the simple model in this notebook produces English-looking text while clearly meaning nothing by it. When you scale up the context window, the training corpus, and the model itself, does anything fundamentally new emerge beyond better next-word prediction? If you think something does, what is it, and where along the scale do you think it enters?
"""),
]
