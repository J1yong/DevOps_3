import sys

def get_valid_input(taxed_total, failed_entry):
        while True:
            quantity = input("quantity: ")
            
            if quantity == "quit":
                print("taxed total: ", taxed_total, "failed entries: ", failed_entry)
                sys.exit()

            elif not quantity.isdigit() : 
                print("invalid input! quantity must be digit")
                failed_entry += 1
                continue

            quantity = int(quantity)

            if quantity < 0: 
                print("quantity must be a positive integer!")
                failed_entry += 1
            elif quantity >= 0: 
                return quantity, failed_entry


def process_delivery(inventory, quantity):
     newinventory = inventory + quantity
     return newinventory
    

def calculate_tax(inventory, tax):
     taxed_ammount = inventory * tax
     taxed_total = inventory + taxed_ammount
     return taxed_total

def generate_report(inventory, taxed_total, failed_entry):
     print("Current inventory: ", inventory, "taxed total: ", taxed_total, "failed_entry: ", failed_entry)

     
def main():
    inventory = 0
    tax = 0.03
    taxed_total = 0
    failed_entry = 0
    while True:
         quantity, failed_entry = get_valid_input(taxed_total, failed_entry)
         inventory = process_delivery(inventory, quantity)
         taxed_total = calculate_tax(inventory, tax)
         generate_report(inventory, taxed_total, failed_entry)

         if inventory >= 500:
              print("inventory has exceed 500!")


main()
