import data
from sandwich_maker import SandwichMaker
from cashier import Cashier


# Make an instance of other classes here
resources = data.resources
recipes = data.recipes
sandwich_maker_instance = SandwichMaker(resources)
cashier_instance = Cashier()





def main():
    machine_on = True

    while machine_on:
        choice = input("What would you like? (small/medium/large/report/off): ")

        if choice == "off":
            machine_on = False

        elif choice == "report":
            for item in resources:
                print(f"{item}: {resources[item]}")

        elif choice in recipes:
            sandwich = recipes[choice]
            ingredients = sandwich["ingredients"]
            cost = sandwich["cost"]

            if sandwich_maker_instance.check_resources(ingredients):
                coins = cashier_instance.process_coins()
                if cashier_instance.transaction_result(coins, cost):
                    sandwich_maker_instance.make_sandwich(choice, ingredients)
        else:
            print("Invalid option.")

if __name__=="__main__":
    main()
