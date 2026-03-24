# Dictionaries

loop_exit = False
bid_dict = {}

# Function to find the largest bid amount
def compare_bid(dic_input):
    winner = ""
    winner_bid = 0
    for person in dic_input:
        if dic_input[person] > winner_bid:
            winner_bid = dic_input[person]
            winner = person

    print(f"{winner} has won the bidding at £{winner_bid}.")


# Main loop which collects names and their bid amounts
while not loop_exit:
    name = input("What is your name? ")
    amount = int(input("How much do you bid? £"))

    bid_dict[name] = amount # saves name and amount in dictionary

    loop = input("Type 'yes' for a new person, 'no' to stop bidding: ").lower()
    print("\n" * 20)
    if loop == "no":
        compare_bid(bid_dict)
        loop_exit = True
    elif loop != "yes":
        print("Oh come on, really? You need one more friend to bid now")
