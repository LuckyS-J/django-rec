import random
import re

WORD_RE = re.compile(r'(\w+|\W+)')


def shuffle_inner_letters(word: str) -> str:

    # check if word is long enough to shuffle
    if len(word) <= 3:
        return word

    first, middle, last = word[0], list(word[1:-1]), word[-1]
    random.shuffle(middle)

    return first + ''.join(middle) + last


# function to keep formating of text (characters like ',', '!' etc.)
def process_text_preserve_punct(text: str) -> str:
    parts = WORD_RE.findall(text)
    result_parts = []
    for p in parts:
        if p.isalpha():
            result_parts.append(shuffle_inner_letters(p))
        else:
            result_parts.append(p)
    return ''.join(result_parts)
