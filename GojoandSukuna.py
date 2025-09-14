import random

print("data info charather")
print("***-------------------------------------------------Gojo----------------------------------***\nHP:158,809\nATK:1280\nDEF:0 - 90%\nPasssive skill :Mugen\nActive skill :Murasaki")
print("***-------------------------------------------------Sukuna------------------------------***\nHP;90,374\nATK:4583\nDEF:50 - 99%\nPassive skill :King of curse\nActive skill :Cleave")
print("************************************************** ROUND START *********************************************                                                                                                                              ")

gojoatack=float(input("Enter gojo Murasaki damage : "))
sukuna_def = random.randint(50,99) #most def by passive skill King of curse

sukuna_got = gojoatack - (gojoatack*(sukuna_def/100)) - gojoatack*0.5 # damagegojo is offset by Sukuna DEF(18.6) and Passive skill King of curse 
if sukuna_got <= 0:
    sukuna_got = 0
print(f"Sukuna got is {sukuna_got}")

sukuna_HP = 90374 - sukuna_got

print(f"Sukuna HP is {sukuna_HP}")

sukunaatack = float(input("Enter Sukuna Cleave damage :"))
sukunaatack1 = sukunaatack * 2 # damage double by passive skill King of curse

gojo_def = random.randint(0,99)

gojo_got = sukunaatack1 - (sukunaatack1*(gojo_def/100)) - sukunaatack1*0.3 # damagsukuna is offset by gojo DEF(34.45) and Passive skill Mugen
if gojo_got <= 0:
    gojo_got = 0
print(f"Gojo got{gojo_got}")

gojo_HP = 158809 - gojo_got

print(f"Gojo HP is {gojo_HP}")
