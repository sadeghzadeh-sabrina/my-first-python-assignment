import os
from dotenv import load_dotenv
load_dotenv()
app_password=os.getenv('PASSWORD')

file=open(file='book_store.txt', mode='r', encoding='utf-8')
user_password=input('enter your password->')
if app_password==user_password:

   books_info=file.readlines()
   all_books=[]
   books_dict={'book_number':[],'book_name':[],'author':[],'genre':[]}

   for book in books_info:
       book=book.strip()
       book_data=book.split(',')
       books_dict['book_number'].append(book_data[0])
       books_dict['book_name'].append(book_data[1].strip())
       books_dict['author'].append(book_data[2])
       books_dict['genre'].append(book_data[3])
       all_books.append(books_dict)

   print(all_books)
   book_name=input('enter book name:')
   #استاد اصلا موفق به حل این نشدم

#تمرین دوم

for value in range(1,10):
    print(f"9*{value}={9*value}")
for value in range(1,10):
    print(f'8*{value}={8*value}')
for value in range(1,10):
    print(f'7*{value}={7 * value}')
for value in range(1, 10):
    print(f'6*{value}={6 * value}')
for value in range(1, 10):
    print(f'5*{value}={5 * value}')
for value in range(1, 10):
    print(f'4*{value}={4 * value}')
for value in range(1, 10):
    print(f'3*{value}={3 * value}')
for value in range(1, 10):
    print(f'2*{value}={2 * value}')
for value in range(1, 10):
    print(f'1*{value}={1 * value}')




#تمرین سوم

from datetime import datetime
my_time='3:00:00'
while True:
    now=str(datetime.now().time())[:8]

    if now == my_time:
        print('now')
    else:
        print('alarm time is not for now')
        break











