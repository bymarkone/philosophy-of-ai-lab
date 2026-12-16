from seminarlab.lab3 import digits, texts


def test_words_keep_inner_apostrophes_and_drop_the_rest():
    assert texts.words("‘Don’t!’ said Alice.") == ["don't", "said", "alice"]


def test_letters_count_capitals_as_small_letters():
    assert texts.letters("Aa b!") == {"a": 2, "b": 1}


def test_after_counts_what_follows_a_word():
    follow = texts.after("the cat saw the dog and the cat", "The")
    assert follow == {"cat": 2, "dog": 1}


def test_the_book_is_there_and_e_is_its_most_common_letter():
    book = texts.alice()
    assert book.startswith("CHAPTER I.") and "Gutenberg" not in book
    assert texts.letters(book).most_common(1)[0][0] == "e"
    assert texts.word_counts(book).most_common(1)[0][0] == "the"


def test_digits_are_small_pictures_with_pixels_between_paper_and_ink():
    images, labels = digits.load()
    assert images.shape == (1797, 8, 8) and labels.shape == (1797,)
    assert images.min() == 0 and images.max() == 1
    assert len(digits.of(7)) > 100
