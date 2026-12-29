import trip
import ui
def main():
    debts =[]
    expenses =[]
    while True:
        ui.print_menu()
        choice = input("Choose:")
        if choice == "1":
            trip.handle_add_friend()
        if choice == "0":
            break



main()


