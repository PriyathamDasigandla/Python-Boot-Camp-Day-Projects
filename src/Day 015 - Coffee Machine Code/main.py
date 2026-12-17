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

# TODO: To create a coffee machine program that can take orders, check resources, process payments (in pennies), and make coffee. The program should also be able to report the 
# current resources and handle user input for different coffee types. We're only having three coffee types: espresso, latte, and cappuccino. Each coffee type has its own 
# ingredients and cost. The program should be able to deduct the used ingredients from the resources after making a coffee and should also handle cases where there are 
# insufficient resources to make a coffee. Additionally, I'm personally including the option to turn off the machine once it is unable to create any more coffee (which means
# less than 50ml of water and 18g of coffee).