#building a translator which replaces vowels with the letter c
# in python even a string is considered as a char.
def translator(phrase):
    translation = ""
    for letter in phrase: # for each and every letter in the phrase, if a vowel is found,it would be replaced
        if letter in "AEIOUaeio":
            if letter.isupper(): # if letter is in upper case, the resp will be converted into upper 'C'
                translation = translation + "C"
            else:
                translation = translation + "c"

        else : # if no vowels are found to replace, the letter as it is will be retained
            translation = translation + letter
    return translation

print(translator(input("Enter a word or a sentence for translation : ")))

