class fileHandling:
    with open('file.txt', 'w', encoding='utf-8') as file:
        file.write('Python Automation')

    with open('file.txt', 'r', encoding='utf-8') as file:
        content = file.read()
        print(content)

    with open('file.txt', 'a', encoding='utf-8') as file:
        file.write(' \nAdvance pythion automation')

    with open('file.txt', 'r', encoding='utf-8') as file:
        content1= file.read()
        print(content1)
