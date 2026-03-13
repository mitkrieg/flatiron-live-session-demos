bill = input("What is the total value of your bill? ")
tip = input("What percentage tip would you like to leave? (don't add a percent symbol)")

total = (int(bill) * (int(tip) /100)) + int(bill) 

print("Your bill total is:", total)