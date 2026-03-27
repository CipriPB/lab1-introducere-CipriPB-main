# user = input("Introduce user: ")
# parola = input("Introduce parola: ")

# parola_stelute = "*" * len(parola)

# print(f"User: {user}")
# print(f"Parola: {parola_stelute}")



li = [1, 3.14, 'a', True]

print("original:", li)

# list() -> copie
li2 = list(li)
print("copy:", li2)

print("reversed:", li[::-1])

li[1] = 'c'
print("modificat:", li)

# tuple (nemodificabil)
t1 = (1, 2, 3)
print("tuple:", t1)

# set din lista li 
s1 = set(li)
print("set din li:", s1)
#1
