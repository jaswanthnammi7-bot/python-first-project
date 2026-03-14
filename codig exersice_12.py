import random

names=input("Enter everybody's name separated by  coma:")
names_list=names.split(",")
#print(names_list)
#length=len(names_list)
#random_choice=random.randint(0,length-1)
person_selected=random.choice(names_list)
print(f"{person_selected} will pay the bill")

