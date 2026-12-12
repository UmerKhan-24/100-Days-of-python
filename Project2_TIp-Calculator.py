
# Tip Calculator

print("Welcome to the Tip Calculator")

bill = float(input("Enter your bill amount: $"))
tip = int(input("Enter Tip per% 10 ,12 ,15 : "))
people = int(input("Enter No. of people paying bill : "))

tip_in_per = tip / 100
bill_with_tip = bill * tip_in_per + bill
each_person_bill =  round(bill_with_tip / people, 2)

print (f"Each person should pay : ${each_person_bill}")
