#electricity bill calculator
units = int(input("enter the units you have consumed->"))
if units <= 100 :
    bill = units * 5

elif units <= 200 :
    bill = units * 7
else :
    bill = units * 10

print ("electricity bill = ", bill)
#check discount
if bill > 2000:
    discount = bill * 10/100
else:
    discount = 0

final_bill = bill - discount

print("total bill :",bill)
print("discount",discount)
print("final bill",final_bill)