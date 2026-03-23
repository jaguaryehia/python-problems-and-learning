
def multiplicationTableForOneNum():
    num = int(input("Please, Enter any number\n"))
    for i in range(1,11):
       print(num, 'X', i,'=',num*i)


def multiplicationTableForOneNum():
    num = int(input("Please, Choose how many times you want\n"))
    for i in range(1,(num+1)):
        print('\n')
        for k in range(1,11):
            print(i, 'X', k, "=", i*k)


def multiplicationTableUserClick():
    for i in range(1,11):
        print('\n')
        input()

        for k in range(1,11):
            print(i, 'X', k, "=", i*k)


def getMax():
    a = int(input("Please, enter first number\n"))
    b = int(input("Please, enter second number\n"))
    c = int(input("Please, enter third number\n"))

    if ((a>b) & (a>c)):
        print(a, "is the highest number")
    elif ((b>a) & (b>c)):
        print(b, "is the highest number")
    else:
        print(c, "is the highest number")

    # or use method
    print(max(a,b,c),"is the highest number")


def alphaVowelLetters(stralpha):
    aph = input("Please, enter an Alphabet")
    if ((aph=='a') | (aph=='e') | (aph=='i') | (aph=='o') | (aph=='u') | (aph=='A') 
        | (aph=='E') | (aph=='I') | (aph=='O') | (aph=='U') ):
        print(aph, 'is a vowel')
    else:
        print(aph, 'is not a vowel')


def getMin():
    a = int(input("Please, enter first number\n"))
    b = int(input("Please, enter second number\n"))
    c = int(input("Please, enter third number\n"))

    if ((a<b) & (a<c)):
        print(a, "is the lowest number")
    elif ((b<a) & (b<c)):
        print(b, "is the lowest number")
    else:
        print(c, "is the lowest number")

    # or use method
    print(min(a,b,c), "is the lowest number")


def evenOrodd():
    num = int(input("Please, enter number\n"))
    if (num%2 == 0):
        print(num, "ia an even number")
    else:
        print(num, "ia an odd number")


import calendar
