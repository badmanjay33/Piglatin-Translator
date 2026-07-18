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

    # 'Y' exception
    if 'y' in word:
        index: int = word.find('y')
        prefix: str = (word[:index])
        for letter in word[:index]:
            if letter not in vowels:
                consonants += letter
            else:
                break
        word = word.removeprefix(prefix)
        print(consonants, word)
        return f'{word}{consonants}ay'

    # Consonants
    elif word[0] not in vowels:
        consonants = ''
        for letter in word:
            if letter not in vowels:
                consonants += letter
            else:
                break
        word = word.removeprefix(consonants)
        return f'{word}{consonants}ay'


print(piglatin_translator('maybe'))