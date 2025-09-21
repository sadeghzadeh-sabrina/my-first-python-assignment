# def show_balance(balance): 1 usage
#     print (f"Mojoudiye shoma (balance) toman ast")
#     return balance
#
# def deposit(balance): 1 usage
#     mablagh_varizi = int(input ("Cheghadr nikhahid variz konid? \n -=>"))
#     if mablagh_varizi › balance:
#        print("Mojoudi kafi nist!")
#        return balance
#     chekasi = int(input("Shomare cardi ke mikhahid be an variz konid? \n =-›"))
#     card_num = input ("Shomare carde khod ra vared konid \n -->")
#     if card_num == "1234":
#        ranz = input ("Ramze Obour: ")
#        if ramz == "1111":
#           balance -= mablagh_varizi
#           print(f"Variz anjam shod! Mojoudive shoma (balance} toman ast.")
#        else:
#             print ("Ranz eshtebah ast!")
#     else:
#         print ("Shonare cardeshtebah ast!")
#     return balance




    # تمرین 2
# def find_max_num(list_of_numbers: list) -> int:
#     max_number = 0
#     for value in list_of_numbers:
#         if value > max_number:
#            max_number = value
#         else:
#             continue
#     return max_number
# numbers = [5, 96, 32, 79]
# c = find_max_num (numbers)
# print(f"max value is {c}.")


#تمرین 3
with open(file='first-names.txt',mode='r', encoding='utf-8')as f:
    names=f.read().split()
count=len(names)
print(count)

if 'Rose' in names:
    print('Rose exists')
else:
    print('no Rose found')
    m_names = [name for name in names if name.startswith(("m", "M"))]
    print("اسامی که با m/M شروع می‌شوند:", m_names)

    a_names = [name for name in names if name.endswith("a")]
    with open("a_names.txt", "w", encoding="utf-8") as f:
        for name in a_names:
            f.write(name + "\n")

    print("اسامی که به a ختم می‌شوند در فایل a_names.txt ذخیره شدند.")









