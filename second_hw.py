age=int(input("please enter your age"))
if 1<= age <6:
    print(f'you are {age} years old')
    print('you are infant')
elif 6<=age<18:
        print(f'you are {age} years old')
        print('you are teenager')
elif 18<=age<45:
            print(f'you are {age} years old')
            print('you are young')
elif 45<=age<60:
                print(f'you are {age} years old')
                print('you are middle-age')
elif 60<=age<=130:
                    print(F'you are {age} years old')
                    print('you are old')
else:
    print('invalid age')




#task 2:
name=['sabrina', 'saina', 'arsha', 'deniz', 'selin']
i=0
while i<len(name):
   if name[i][0]=='s':
       print(f'first character of the name {name[i]} is s.')
   i=i+1







#task 3
my_str= 'sa3b5r87in2a'
print(len(my_str))
i=0
while i<len(my_str):
    if my_str[i].isdigit():
        print(my_str[i])
    i=i+1


    
