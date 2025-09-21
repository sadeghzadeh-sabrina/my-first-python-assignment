print("insert your card please")

#right after the card is inserted
print("please inert your password")

password=input(" -> ")
if password.isdigit():
    print("password accepted")
else:
    print("try again")
    # اینجا خواستم break رو اضافه کنم نشذ

balance=600
while True:
    print('1.show card balance')
    print('2.deposit to account')
    print('3. card withdrawal')
    print('4.exit')

    number=int(input("choose one of the number\n->"))
    if number== 1:
     print(f"your card balance is {balance}")



    elif number==2:
        amount=(input('please enter the amount\n->'))
        amount=float(amount)
        current_balance= balance+amount
        print(f"current_balance:\n{current_balance}")

    elif number==3:
     amount=float(input('how much do you want to withdrawal\n->'))

     if amount>balance:
        print("not enough money")
         # متوجه مشکل این قسمت نمیشم
     else:
         withdrawal= amount
         lefts= balance-withdrawal
         print(f'money that lefts for you{ lefts}')

    elif number==4:
        print('exit')
        break




# second task

my_text=('''python is a high-level, general-purpose programming language. Its design philosophy emphasizes code
readability with the use of significant indentation. Python is dynamically 
type-checked and garbage-collected. It supports multiple programming paradigms, including
structured (particularly procedural), object-oriented and functional programming.
Guido van Rossum began working on Python in the late 1980s as a successor 
to the ABC programming language, and he first" released it in 1991 as Python 0.9.0.
Python 2.0 was released in 2000. Python 3.0, released in 2008, was a major revision not completely
backward-compatible with earlier versions. Python 2.7.18, released in 2020, was the last release of
Python Python consistently ranks as one of the 
most popular programming languages, and it has gained widespread 
use in the machine learning community.''')
#QUESTION NUMBER 1
words= my_text.split()
print('number of the words:', len(words))
#در انجام سوال 2 و 3 مشکل داشتم و چون قراره این جلسه حلش کنیم حل نکردم