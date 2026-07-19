from string import punctuation

vowels: list[str] = ['a', 'e', 'i', 'o', 'u']

def piglatin_translator(word: str) -> str:
    # Vowels
    if word[0] in vowels:
        return word + 'way'

    # 'Qu' exception
    consonants: str = ''
    if 'qu' in word:
        index: int = word.find('qu')
        i: int = 0
        while i < len(word):
            if i == index:
                consonants += word[index: index + 2]
                i += 2
                continue
            if word[i] not in vowels:
                consonants += word[i]
                i += 1
            else:
                break
        word = word.removeprefix(consonants)
        return f'{word}{consonants}ay'

    # 'y' exception
    failed_y_exception = False
    if 'y' in word and 'y' != word[0]:
        consonants: str = ''
        index: int = word.find('y')
        i: int = 0
        while i < index:
            if word[i] in vowels:
                failed_y_exception = True
                break
            else:
                consonants += word[i]
                i += 1
    else:
        failed_y_exception = True

    # Consonants
    if word[0] not in vowels and failed_y_exception:
        consonants = ''
        for letter in word:
            if letter not in vowels:
                consonants += letter
            else:
                break
        word = word.removeprefix(consonants)
        return f'{word}{consonants}ay'

    return f"{word[index:]}{consonants}{'ay'}"


def input_validator(text: str) -> str:
    translated_words: list[str] = []

    # Remove whitespaces
    text = text.strip().lower()

    # Split the string
    words: list[str] = text.split()

    # Strip each word for punctuations
    """prefixed_punctuation: str = ''
    suffixed_punctuation: str = ''
    for word in words:
        for punc in punctuation:
            if punc in word:
                ..."""

    i = 0
    while i < len(words):
        words[i] = words[i].strip(punctuation)
        i += 1


    # Translate each word
    for word in words:

        # Skip translating alphanumeric words
        if word.isnumeric():
            translated_words.append(word)
            continue

        else:
            translated_words.append(piglatin_translator(word))

    return ' '.join(translated_words)


if __name__ == '__main__':
    test_words = {
        # SCENARIO 1: 'Y' is the vowel (The Catcher MUST grab these)
        "rhythm": "ythmrhay",
        "fly": "yflay",
        "myth": "ythmay",
        "gym": "ymgay",
        "psychology": "ychologypsay",

        # SCENARIO 2: 'Y' is at the start (The Catcher MUST ignore these)
        "yellow": "ellowyay",
        "youth": "outhyay",
        "yawn": "awnyay",

        # SCENARIO 3: Standard vowel comes first (The Catcher MUST ignore these)
        "play": "ayplay",
        "say": "aysay",
        "mayor": "ayormay",
        "beyond": "eyondbay",

        # STANDARD RULES (Just to make sure nothing else broke!)
        "apple": "appleway",  # Starts with vowel
        "quiet": "ietquay",  # 'qu' exception
        "square": "aresquay",  # 'qu' exception with consonants before it
        "glove": "oveglay"  # Standard consonant cluster
    }

    for word in test_words:
        print(f'{piglatin_translator(word)}: {test_words[word]} ans: ', end='')
        print('yes' if piglatin_translator(word) == test_words[word] else 'no')

    #print(piglatin_translator('glove'))
