x = "      this is a sentence in code.   "
text_list = "apples, oranges, bananas, pears"
weird_text = 'hello _ my name is _ whats yours'

print(x[::-1])

for character in x:
    print(character)

fruits = text_list.split(', ')

print(fruits[2])

print(weird_text.split(' _ '))

print(x.upper())
print(x.lower())
print(x.title())
print(x.strip())

long_text = """

fglewkrhpgwefkjb

fegwroghoihj

fewdjhvoewihjf

feworgihbowprijn

"""


print(long_text.title())
print('long text has this many characters:', len(long_text))

print(x + text_list + weird_text)