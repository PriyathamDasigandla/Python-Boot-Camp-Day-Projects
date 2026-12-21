MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

activeMachine = True
profit = 0.0

# TODO: To create a coffee machine program that can take orders, check resources, process payments (in pennies), and make coffee. The program should also be able to report the 
# current resources and handle user input for different coffee types. We're only having three coffee types: espresso, latte, and cappuccino. Each coffee type has its own 
# ingredients and cost. The program should be able to deduct the used ingredients from the resources after making a coffee and should also handle cases where there are 
# insufficient resources to make a coffee. Additionally, I'm personally including the option to turn off the machine once it is unable to create any more coffee (which means
# less than 50ml of water and 18g of coffee).

#function so we give valid input for number of coins inserted
def coinCheck(coin):
    while True:
        try:
            amount = int(input(f"How many {coin}?: "))
            if amount >= 0:
                return amount
        except ValueError:
            pass
        print("Smartass, enter a valid number")

print("Welcome to the Coffee Machine!")
while activeMachine:
    currentDilemma = input("What would you like? (Espresso/Latte/Cappuccino) (Report/Quit): ")
    if currentDilemma.strip().lower() == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Profit: ${profit:.2f}")
    elif currentDilemma.strip().lower() == "quit":
        print("Turning off the coffee machine. Goodbye!")
        activeMachine = False
    elif currentDilemma.strip().lower() in MENU:
        coffee = currentDilemma.strip().lower()

        # Checking resources needed and handles insufficient resources
        lowInput = []
        for item, quantity in MENU[coffee]["ingredients"].items():
            if resources[item] < quantity:
                lowInput.append(item)
        if lowInput:
            print(f"Sorry, there is not enough {', '.join(lowInput)}.")
            continue

        print("Please insert coins.")
        checkQuarter = coinCheck("quarters") * 0.25
        checkDime = coinCheck("dimes") * 0.1
        checkNickel = coinCheck("nickels") * 0.05
        checkPenny = coinCheck("pennies") * 0.01
        moneyGiven = round(checkQuarter + checkDime + checkNickel + checkPenny, 2)

        if moneyGiven < MENU[coffee]["cost"]:
            print("Sorry, that's not enough money. Money refunded.")
        else:
            change = round(moneyGiven - MENU[coffee]["cost"], 2)
            profit += MENU[coffee]["cost"]
            for item, quantity in MENU[coffee]["ingredients"].items():
                resources[item] -= quantity
            print(f"Here is ${change:.2f} in change.")
            print(f"Here is your {coffee.capitalize()}. Enjoy!")

    elif currentDilemma.strip().lower() == "quit":
        print("Turning off the coffee machine. Goodbye!")
        activeMachine = False
        continue

    else:
        print("*incorrect buzzer*, Check your spelling and try again.")
        continue

    if resources["water"] < 50 or resources["coffee"] < 18:     #minimum resources needed to make anything
        print("The machine is out of resources and cannot make any more coffee. Shutting down.")
        activeMachine = False