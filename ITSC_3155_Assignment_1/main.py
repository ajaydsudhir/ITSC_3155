### Data ###

# Data dictionary for recipes in the sandwich maker
recipes = {
    "small": {
        "ingredients": {
            "bread": 2,  ## slice
            "ham": 4,  ## slice
            "cheese": 4,  ## ounces
        },
        "cost": 1.75,
    },
    "medium": {
        "ingredients": {
            "bread": 4,  ## slice
            "ham": 6,  ## slice
            "cheese": 8,  ## ounces
        },
        "cost": 3.25,
    },
    "large": {
        "ingredients": {
            "bread": 6,  ## slice
            "ham": 8,  ## slice
            "cheese": 12,  ## ounces
        },
        "cost": 5.5,
    }
}

# Data dictionary for resources available in the sandwich maker
resources = {
    "bread": 12,  ## slice
    "ham": 18,  ## slice
    "cheese": 24,  ## ounces
}


### Complete functions ###
# Class defined for sandwich maker operations
class SandwichMachine:

    # Initialization function for instantiation
    def __init__(self, machine_resources):
        """Receives resources as input.
           Hint: bind input variable to self variable"""
        self.machine_resources = machine_resources

    # Function to check availability of resources
    def check_resources(self, ingredients):
        """Returns True when order can be made, False if ingredients are insufficient."""
        bread = ingredients["bread"] <= self.machine_resources["bread"]
        if (not bread):
            print("Sorry there is not enough bread.")
            return False
        ham = ingredients["ham"] <= self.machine_resources["ham"]
        if (not ham):
            print("Sorry there is not enough ham.")
            return False
        cheese = ingredients["cheese"] <= self.machine_resources["cheese"]
        if (not cheese):
            print("Sorry there is not enough cheese.")
            return False
        if (bread and ham and cheese):
            return True

    # Function to calculating value of user payment
    def process_coins(self):
        """Returns the total calculated from coins inserted.
           Hint: include input() function here, e.g. input("how many quarters?: ")"""
        large_dollars =  int(input("How many large dollars? : "))
        half_dollars = int(input("How many half dollars?  : "))
        quarters = int(input("How many quarters?      : "))
        nickels = int(input("How many nickels?       : "))
        total = float(large_dollars + (half_dollars/2) + (quarters/4) + (nickels/20))
        return total

    # Function to determine if payment is sufficient to process order
    def transaction_result(self, coins, cost):
        """Return True when the payment is accepted, or False if money is insufficient.
           Hint: use the output of process_coins() function for cost input"""
        if (coins >= cost):
            return True
        else:
            return False

    # Function to make sandwich and update the stock of resources
    def make_sandwich(self, sandwich_size, order_ingredients):
        """Deduct the required ingredients from the resources.
           Hint: no output"""
        self.machine_resources["bread"] -= order_ingredients[sandwich_size]["ingredients"]["bread"]
        self.machine_resources["ham"] -= order_ingredients[sandwich_size]["ingredients"]["ham"]
        self.machine_resources["cheese"] -= order_ingredients[sandwich_size]["ingredients"]["cheese"]

### Make an instance of SandwichMachine class and write the rest of the codes ###

# Instantiation of Class
Sw_Machine = SandwichMachine(resources)
on = True
while on:
        # User input not case-sensitive
        option = input("What would you like? (small/medium/large/off/report): ").lower()

        # Case of breaking from loop and terminating program
        if option == "off":
            on = False

        # Case to display all available resources in sandwich maker to user
        elif option == "report":
            print("\nBread  : ", Sw_Machine.machine_resources["bread"], "slice(s)")
            print("Ham    : ", Sw_Machine.machine_resources["ham"], "slice(s)")
            print("Cheese : ", Sw_Machine.machine_resources["cheese"], "ounce(s)\n")

        # Make sandwich based on user request
        elif option in recipes:
            # Check if resources are available
            if Sw_Machine.check_resources(recipes[option]["ingredients"]):
                print("\nPlease insert coins.")
                # Calculate user payment
                coins = float(Sw_Machine.process_coins())
                # Check user payment
                if Sw_Machine.transaction_result(coins, recipes[option]["cost"]):
                    # Display change returned to user
                    print("\nHere is ${:.2f} in change.\n".format(coins - recipes[option]["cost"]))
                    # Making sandwich
                    Sw_Machine.make_sandwich(option, recipes)
                    # Display that the sandwich is provided to the user
                    print("{} sandwich is ready. Bon appetit!\n".format(option.upper()))
                else:
                    # If money is insufficient display message
                    print("\nSorry that's not enough money. Money refunded.\n")

        # Wrong input verification
        else:
            print("\nCheck your entered option.\n")