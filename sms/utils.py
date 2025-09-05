from tabulate import tabulate

def print_table(data, headers):
    if data:
        print(tabulate(data, headers=headers, tablefmt="fancy_grid"))
    else:
        print("No records found.")