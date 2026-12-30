# goal: a systsem that shifts the text by a given numer (1-26) that corresponds to the number of letters ahead
# in the alphabet that character will be shifted 
# ex: abba (key: 3) -> deed

# how it will be done: implementing a system that reads the users input text, their desired shift (key)
# and outputs the shift by comparing that letter against the value in a map
letter_to_num = {
    'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 4, 'f': 5, 'g': 6,
    'h': 7, 'i': 8, 'j': 9, 'k': 10, 'l': 11, 'm': 12, 'n': 13,
    'o': 14, 'p': 15, 'q': 16, 'r': 17, 's': 18, 't': 19, 'u': 20,
    'v': 21, 'w': 22, 'x': 23, 'y': 24, 'z': 25
}

reverse_dict = {v: k for k, v in letter_to_num.items()}

def caesar_cipher(key, text) -> str:    

    newstring = ''
    
    for t in text:
        newstring += reverse_dict[(letter_to_num[t] + key) % 26]
    
    print(newstring)



text = input("Enter your text: ").lower()
key = int(input("Enter your shift key: "))

caesar_cipher(key, text)
