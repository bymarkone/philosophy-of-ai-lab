from tools.nb import code, form, md, setup


def cells():
    return [
md("""
# Part B — What comes next?

Part A ended with a question: after `the`, what comes next? In 1948 Claude Shannon, an engineer at Bell Telephone Laboratories, built a theory on that question. His idea of a text is the idea of Part A. A text comes out of a source, one letter at a time. Each letter is drawn from a distribution, and which distribution depends on the letters that came just before.

He then did something nobody had done. He took a book and wrote fake English by hand, using nothing but the book's statistics. This notebook does what he did, with a machine in place of his patience.
"""),
setup(),
md("""
## 1. Shannon's trick, by hand

Here is his method, in his words:

> "one opens a book at random and selects a letter at random on the page. This letter is recorded. The book is then opened to another page and one reads until this letter is encountered. The succeeding letter is then recorded. Turning to another page this second letter is searched for and the succeeding letter recorded, etc."
>
> — Shannon, *A Mathematical Theory of Communication*, section 3

Our book is *Alice's Adventures in Wonderland*, in small letters, with everything except letters and spaces removed. That leaves 27 symbols, as in the paper. The cell below is Shannon's method, line for line. It is the only code in this notebook you need to read.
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
That is not English. But it is not noise either. The words have English lengths. Vowels and consonants take turns. You could almost read it aloud.

The machine looked back **one** letter. It knows that after `q` comes `u` and after `t` often comes `h`, and nothing else.

**Try this.** Change `look_back=1` to `0`, then `2`, `3`, `4`. With 0 the machine ignores what it wrote and just picks letters as often as the book uses them. Watch at which number the first real words appear.
"""),
md("""
## 2. Let it look back

The same machine, with sliders. **look_back** is how many letters back it may look. **roll_again** makes it write a different text from the same knowledge.

For 0, 1 and 2 the cell also prints what Shannon got in 1948, doing this by hand.
"""),
form("""
#@title The machine writes { run: "auto" }
look_back = 0  #@param {type:"slider", min:0, max:10, step:1}
roll_again = 1  #@param {type:"slider", min:1, max:20, step:1}

from seminarlab.lab3.ngrams import read, copied, shannon_wrote, LETTERS, WORDS

machine = read(texts.alice(), look_back)
print(f"The machine, looking back {look_back} letter(s):")
print()
print(wrap(machine.write(420, seed=roll_again)))
if shannon_wrote(LETTERS, look_back):
    print()
    print("Shannon, 1948, by hand:")
    print()
    print(wrap(shannon_wrote(LETTERS, look_back)))
"""),
md("""
Go up one step at a time and read each result aloud.

- **0.** Letters in the right amounts, in no order. Plenty of `e`, plenty of spaces.
- **1 and 2.** Sounds like a language. No words yet, or only by accident.
- **3 and 4.** Real words, in an order that means nothing.
- **5 and 6.** Phrases. The Mock Turtle and the Queen turn up. It sounds like *Alice*.
- **8 and more.** Whole sentences that are almost right.

Nobody told the machine what a word is, or a vowel, or that English has a `the`. At every step it does one thing: look at the last few letters, and draw the next one.

Shannon noticed that the results are better than they have a right to be:

> "The resemblance to ordinary English text increases quite noticeably at each of the above steps. Note that these samples have reasonably good structure out to about twice the range that is taken into account in their construction."
>
> — section 3

### What the machine sees

What does "draw the next letter" mean? It means a distribution, like the ones in Part A, and a different one for every situation. Type a few letters and see what the machine expects after them. `␣` under the last bar is the space.
"""),
form("""
#@title What comes after...? { run: "auto" }
after = "th"  #@param {type:"string"}

from seminarlab.lab3.textplots import draw_next, film_writing, draw_questions

draw_next(read(texts.alice(), len(plain(after))), after);
"""),
md("""
After `th` the machine is almost sure: `e`. Try `q`. Try `alic`. Then try `e` or `s`, where it is much less sure. Some situations leave one tall bar. Others leave many small ones. Keep that difference in mind for section 6.

And here is the machine at work, one letter at a time. On top is what it has written. Below is what it expects next. The red bar is the letter the dice picked. Step through it: the dice do not always pick the tallest bar.
"""),
code("""
film_writing(read(texts.alice(), 3), length=40, seed=3)
"""),
md("""
## 3. Words instead of letters

Shannon did not go on to five or six letters. He says why:

> "It would be interesting if further approximations could be constructed, but the labor involved becomes enormous at the next stage."

So he jumped to whole words. The machine now looks back a number of **words** and draws the next word.
"""),
form("""
#@title The machine writes, word by word { run: "auto" }
words_back = 1  #@param {type:"slider", min:0, max:4, step:1}
roll_again = 1  #@param {type:"slider", min:1, max:20, step:1}

machine = read(texts.alice(), words_back, WORDS)
written = machine.write(90, seed=roll_again)
print(f"The machine, looking back {words_back} word(s):")
print()
print(wrap(written))
print()
print(f"Copied word for word from the book: {copied(written, texts.alice(), run=40):.0%} of it.")
if shannon_wrote(WORDS, words_back):
    print()
    print("Shannon, 1948, by hand:")
    print()
    print(wrap(shannon_wrote(WORDS, words_back)))
"""),
md("""
With one word back you get sentences that begin sensibly and then wander off. That is Shannon's "attack on an English writer that the character of this", and he was pleased with it.

Now go to 2, 3, 4 and watch the last line under the text. The writing gets better and better, and more and more of it is **copied**. With four words back the machine is not writing. It is reciting the book. The book is short, so after four words there is usually only one way it ever went on.

This is Part A's model with ten humps and twenty people. The machine has stopped learning English and started learning *Alice* by heart. More looking back only helps if there is more text to look back in.
"""),
md("""
## 4. Your text

The machine has no idea it is doing English. Give it another text and it does that one instead. Pick the German book from the menu. Or paste a text of your own between the quotation marks below: an essay, song lyrics, a few pages of anything. It needs at least 2,000 characters.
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
print(f"The machine read {which}")
print()
print(wrap(written))
print()
print(f"Copied word for word from what it read: {copied(written, source, run=20):.0%} of it.")
"""),
md("""
Same machine, same few lines of code, and now it writes something that sounds German, with `sch` and `ung` and words of the right length. It learned that from one story.

If you pasted a short text, push **look_back** up and watch the copied share. A short text is learned by heart very quickly.
"""),
md("""
## 5. Game: you against the machine

Shannon turned this around. If the machine can predict letters, so can you, and you have read far more English than it has. So play against it.

You both see the beginning of a sentence. You both guess the next letter. Then the letter is shown, and so on for 20 letters. Type one letter and press Enter. For a space, just press Enter.

The sentences are not from the book. Pick one with **sentence_number**, and set how far back the machine may look.
"""),
form("""
#@title Guess the next letter
sentence_number = 1  #@param [1, 2, 3, 4, 5] {type:"raw"}
machine_looks_back = 3  #@param {type:"slider", min:0, max:6, step:1}

from seminarlab.lab3.game import play, sentence, with_gaps, without_vowels

play(read(texts.alice(), machine_looks_back), sentence(sentence_number), rounds=20);
"""),
md("""
Play it twice, with the machine at 1 and at 5.

Think about how you guessed. Not from the last three letters. You guessed from the word you saw coming, from grammar, from what a sentence about weather or bread is likely to say. The machine has none of that. It has three letters and a table.

And yet it is not hopeless against you. That is the uncomfortable part.
"""),
md("""
## 6. How surprising is a letter?

Shannon wanted a number for all this. Here is the idea without the formula.

I think of a letter. You find it by asking yes/no questions. If all 27 symbols are equally likely, you need a little under 5 questions (halve 27 five times and you are down to one). That is a text with no pattern at all. Each letter is a complete surprise.

If you know that the letter comes after `th`, you start with "is it an e?" and you are usually done after one question. The better you can predict, the fewer questions you need. **The number of questions is the surprise**, and Shannon's name for it is *entropy*.

The picture shows how many questions per letter the machine needs, for each look-back. The grey line is text it has read. The red line is the last tenth of the book, which we kept hidden from it.
"""),
code("""
draw_questions(texts.alice());
"""),
md("""
Read the red line first. Knowing only how common each letter is, the machine needs about 4 questions. Looking back one letter, about 3. By four letters back it is under 2. Most of what there is to say about the next letter has already been said by the letters before it.

Shannon's own estimate:

> "The redundancy of ordinary English, not considering statistical structure over greater distances than about eight letters, is roughly 50%. This means that when we write English half of what we write is determined by the structure of the language and half is chosen freely."
>
> — section 7

Now look at where the two lines part. On text the machine has read, more look-back always helps: the grey line goes on down. On new text the red line turns and goes **up** after four letters. The machine that looks back eight letters is less surprised by *Alice* and more surprised by English. You have seen this three times now: ten humps in Part A, reciting the book in section 3, and here as a number. Part D is about nothing else.

### Half of it is not needed

If half of what we write is fixed by the language, you should be able to throw letters away and still read the text. Shannon proposed exactly this as a test:

> "A second method is to delete a certain fraction of the letters from a sample of English text and then let someone attempt to restore them. If they can be restored when 50% are deleted the redundancy must be greater than 50%."
>
> — section 7

Read the sentence below aloud to your neighbour. Then take out more.
"""),
form("""
#@title Take letters out { run: "auto" }
sentence_number = 2  #@param [1, 2, 3, 4, 5] {type:"raw"}
letters_taken_out = 30  #@param {type:"slider", min:0, max:90, step:5}

print(with_gaps(sentence(sentence_number), letters_taken_out / 100, seed=sentence_number))
print()
print("And with only the vowels gone:   ", without_vowels(sentence(sentence_number)))
"""),
md("""
For most people the sentence stops being readable somewhere around half. That is Shannon's 50%, found with your own eyes. The vowels are almost free: without them the sentence is shorter and nearly as clear.

When you fill in a missing letter you are doing what the machine does. You are drawing from a distribution over what could stand there.
"""),
md("""
## For the room

This is the second paragraph of Shannon's paper:

> "The fundamental problem of communication is that of reproducing at one point either exactly or approximately a message selected at another point. Frequently the messages have meaning; that is they refer to or are correlated according to some system with certain physical or conceptual entities. These semantic aspects of communication are irrelevant to the engineering problem. The significant aspect is that the actual message is one selected from a set of possible messages."
>
> — Shannon, *A Mathematical Theory of Communication*, introduction

He set meaning aside, on purpose, to get a theory of telephone lines. Everything in this notebook is on his side of that line. The machine never knew what a rabbit is.

The language models of today play the game of section 5: given the text so far, what comes next? Three things have changed. They look back thousands of words, not four. They have read a large part of everything ever written, not one book. And in place of a table of counts they have a network, like Lab 2's, that has to squeeze the regularities of all that text into its weights. That is Lab 4.

So here is the question. The machine in this notebook wrote English-looking text and meant nothing by it. If you make the look-back longer and the book bigger, is anything added besides more of the same? If you think something is, say what it is, and at which step it comes in.
"""),
]
