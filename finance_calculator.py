#Program that allows user to choose between an investment or home loan repayment calculator
import math

#The user is given a choice of which calculation he or she will do as output to the screen
print("Investment - to calculate the amount of interest you'll earn on your investment.")
print("Bond - to calculate the amount you'll have to pay on a home loan.")

#user gives type of calculation as input 
calculator = input("Please select calculator (investment or bond)").lower()
#if user chooses an investment
if calculator == "investment":
    amount = float(input("How much are money are you depositing"))
    interest_rate = float(input("What is the interest rate on your investment"))
    number_years = int(input("How many years are you planning on investing?"))
    choose_interest = input("Please select kind of interest (simple or compound interest)").lower()
    interest = interest_rate / 100
    if choose_interest == "simple":
        Amount_invested = amount * (1 + interest * number_years)
        print(f"The amount invested is {Amount_invested} at an interet rate of {interest}")
    elif choose_interest == "compound":
        Amount_invested = amount * math.pow((1 + interest), number_years)
        print(f"The amount invested is {Amount_invested} at an interest rate of {interest}")
    else:
        print("Error wrong selection selected. You must choose either (Simple or Compound interest)")      

    
#if user chooses a bond, bond value is calculated   
elif calculator == "bond":
    house_value = float(input("Please enter the present house value"))
    interest_rate = float(input("Enter the interest rate"))
    number_of_months = int(input("Please enter the number of months they plan to repay the bond"))
    interest = (interest_rate / 100) / 12
    repayment = (interest * house_value)/(1 - (1 + interest)**(-number_of_months))
    print(f" The repayment amount is R{repayment} over {number_of_months} months") # output the repayment of the loan inclusive of interest
  
else:
    #Error displayed if user chose another option instead of investment of bond
    print("Error wrong choice selected. You must choose either (investment or bond)")   
    
     
    
    
                           
      