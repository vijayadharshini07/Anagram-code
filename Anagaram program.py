from itertools import permutations
word = input("Enter a word: ")
anagrams = permutations(word)
print("All possible anagrams:")
for p in anagrams:
    print(''.join(p))
