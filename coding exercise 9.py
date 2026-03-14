size = input("What size pizza you want(S/M/L)?")
bill = 0
if size == 'S' or size =='s':
    bill +=100
    print("small pizza price is 100 rs.")
elif size == 'M' or size == 'm':
    bill += 200
    print("medium pizza price is 200 rs.")
else:
    bill += 300
    print("Large pizza price is 300 rs. ")

add_pepperoni = input("Do you want pepperoni(Y/N)? ")
if add_pepperoni == 'Y' or add_pepperoni == 'y':
    if  size == 'S' or size == 's':
        bill += 30
    else:
        bill += 50

    extra_cheese = input("Do you want cheese(Y/N)")
    if extra_cheese =='Y' or extra_cheese == 'y':
        bill += 20



