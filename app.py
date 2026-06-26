print("Monthly Bill Budget Visualizer")

def input_bills():

    bills = []
    amounts = []
    user_input = True

    while user_input:

        print("Enter bill description: ")
        bill_description = input()
        bills.append(bill_description)

        print("Enter amount: ")
        bill_amount = input()
        amounts.append(bill_amount)

        print("Add another? (y/n)")
        answer = input()
        if answer == 'n':
            user_input = False

    return bills, amounts

def print_bills(bills, amounts):

    total = 0

    print("This month's bill budget")

    for bill, amount in zip(bills, amounts):
        total += float(amount)
        print(f"{bill} Bill for ${amount}")

    print(f"Monthly Total: {total}")

def main():

    bills_list, amounts = input_bills()

    print_bills(bills_list, amounts)

if __name__ == "__main__":
    main()