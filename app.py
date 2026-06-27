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
        bill_amount = float(input())
        amounts.append(bill_amount)

        print("Add another? (y/n)")
        answer = input()
        if answer == 'n':
            user_input = False

    return bills, amounts

def print_bills(bills, amounts):

    total = 0

    print("This month's bills\n")

    for bill, amount in zip(bills, amounts):
        total += amount
        print(f"{bill:<20}\t\t{f'${amount:.2f}':>12}\n")

    splitter = '-' * 45
    print(f"\n{splitter}")
    print(f"Total:\t\t\t\t{f'${total:.2f}':>12}")

def write_bills_to_file(bills, amounts):
    
    total = 0
    splitter = '-' * 32

    with open('file.txt', 'w') as f:
        f.write('Bills\n\n')
        for bill, amount in zip(bills, amounts):
            total += amount
            f.write(f"{bill:<20}{f'${amount:.2f}':>12}\n")

        f.write(f'\n{splitter}\n')
        f.write(f"Total:\t\t\t\t{f'${total:.2f}':>12}")


def main():

    bills_list, amounts = input_bills()

    print_bills(bills_list, amounts)
    write_bills_to_file(bills_list, amounts)


if __name__ == "__main__":
    main()