import csv 


def display_expenses():

    with open('expenses.csv', 'r') as f:

        reader = csv.DictReader(f)

        for row in reader:

            print(f"""
                  
            Amount: ${float(row['amount']):.2f}

            Category: {row['category']}

            Description: {row['description']}

            --------------------

            """)

def calculate_category_totals():

    category_totals = {}

    with open('expenses.csv', 'r') as f:

        reader = csv.DictReader(f)

        for row in reader:

            category = row['category']

            amount = float(row['amount'])

            if category in category_totals:

                category_totals[category] += amount

            else:

                category_totals[category] = amount

        for category, total in category_totals.items():

            print(f"{category}: ${total:.2f}")


def find_highest_expense():

    highest_expense = 0

    highest_row = None

    with open('expenses.csv', 'r') as f:

        reader = csv.DictReader(f)

        for row in reader:

            amount = float(row['amount'])

            if amount > highest_expense:

                highest_expense = amount

                highest_row = row

    if highest_row:

        print(f"""
              
    Category: {highest_row['category']}

    Description: {highest_row['description']}

    Amount: ${highest_expense:.2f}
    
    """)
        

def calculate_total():

    total = 0

    with open('expenses.csv', 'r') as f:

            reader = csv.DictReader(f)

            for row in reader:

                total += float(row['amount'])

    print(f"${total:.2f}")
        

def main():

    print("All Expenses:")

    display_expenses()

    print("\nCategory Totals:")

    calculate_category_totals()

    print("\nHighest Expense:")

    find_highest_expense()

    print("\nTotal Expenses:")

    calculate_total()


if __name__ == "__main__":

    main()
