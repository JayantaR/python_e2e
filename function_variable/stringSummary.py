from os.path import split

text='Learn python'
print(text)
print(text.split(' '))
print(text[0:3])
print(text.swapcase())
print(text[::-1])
print(text.upper())
print(text.lower())
words =['I','Can','Do','Anything','Great']
print(' '.join(words))

sentence='I love python programming'
words = sentence.split()
print('Words are: ', words)
reversedVal=reversed(words)
newString= ' '.join(reversedVal)
print('Reversed string is: ', newString)