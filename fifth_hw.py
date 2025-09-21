# #task one
def count_numbers(text:str)->int:
    counter=0
    for ch in text:
        if ch.isnumeric():
            counter+=1
    return counter

with open('artificial intelligence.txt', 'r', encoding='utf-8') as f:

     my_str=f.read()
print(count_numbers(my_str))

#task two

def energy_geraneshy(m:float,h:float,g:float=9.8)->float:
    """

    m:jerm
    h: ertepha
    g:geranesh zamin
    khoroji:
    u: energy potansiel

    """
    return m*h*g
m=float(input('please input m->'))
h=float(input('please input h->'))
u=energy_geraneshy(m,h)
print('energy_potansiel:',u,'zhol')


#task three
import os
def create_files(n_files:int=10)->str:
    if os.path.exists("my_files"):
        pass
    else:
        os.mkdir("my_files")
    for i in range(1,n_files):
        f=open(file=f"my_files/file_{i}", mode="w")
    return f"{n_files} files created."
print(create_files())

