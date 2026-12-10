pets = { "clockwork mouse": 4500,
         "teddy bear friend": 11000, 
         "ezo flying squirrel": 70000
}
goal=input("Which pet do you want? ").strip().lower()

pcash=int(input("How many gingerbread do you have? "))

sum = int(input("How many " + goal + " do you want? "))

if goal in pets:
    amount = (pets[goal]*sum) - pcash
    if amount <= 0:
        print(f"You have enough gingerbread for {goal.title()}!")
    else:
        print(f"You will need {amount} more gingerbread")
else:
    print("pet not found")
    

