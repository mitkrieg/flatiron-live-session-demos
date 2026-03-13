nums = [1,2,3,4,6,7,8,9,5,4,67,3,6]
text = ["hello","this is a sentence", "my name is mitch", "yayayayay"]
mixture = [1,2,'a',2]
list_of_lists = [
    [1,2,3,4,5],
    ['lets', 'go','fly', 'a', 'kite'],
    mixture
]

# 
for element in list_of_lists:
    # iterating over numbers
    # if element < 5:
    #     print('Small number!', element)
    # elif element == 67:
    #     print('Biggest number!', element)
    # else:
    #     print('Other')


    # Iterating over text
    # if element == 'hello':
    #     print('👋')
    # else:
    #     print('Another phrase')

    for subelement in element:
        print(subelement)
