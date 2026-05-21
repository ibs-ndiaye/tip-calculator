bill_amount = float(input("Enter the bill amount: ")) # Asking user for the bill amount
tip_percentage = float(input("Enter the tip percentage: ")) / 100 # Asking user for the tip percentage and converting it to decimal
tip_amount = bill_amount * tip_percentage # Calculating the tip amount
final_amount = bill_amount + tip_amount # Calculating the final amount by adding the tip to the original bill amount
print("The total bill amount including tip is:", final_amount) # Printing the final amount to the user