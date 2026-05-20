import pandas

data = pandas.read_csv("nato_phonetic_alphabet.csv")
_dict = {row.letter: row.code for (index, row) in data.iterrows()}
print(_dict)

def generate_dict():
    word = input("Enter a word: ").upper()
    try:
        word_list = [_dict[letter] for letter in word]
    except KeyError:
        print("Sorry, only letters in the alphabet please")
        generate_dict()
    else:
        print(word_list)

generate_dict()