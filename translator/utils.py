vowels = ['a', 'e', 'i', 'o', 'u']

def piglatin_translator(word):
    # Vowels
    if word[0] in vowels:
        return word + 'way'

    # Consonants
    elif word[0] not in vowels:
        consonants = ''
        for letter in word:
            if letter not in vowels:
                consonants += letter
            else:
                break
        word = word.removeprefix(consonants)

        print(f'{word = } \n{consonants = }')
        return f'{word}{consonants}ay'

