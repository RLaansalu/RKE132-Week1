#kirjutada program, mis kysib kasutajalt nime ja tervitab teda nimepidi

#Algus
#küsi kasutajlt eesnimi
#salvesta väärtus muutujasse fist_name
#väljasta tervitust "Hello, <eesnimi>!"
# lopp


first_name = input("Enter your first name:")
last_name = input("Enter your last name:")
#print("Hello, "+ first_name + "!")
print(f"Hello, {first_name} {last_name}!")