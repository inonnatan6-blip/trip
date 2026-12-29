import trip
import ui
def main():
    friends =[]
    while True:
        ui.print_menu()
        choice = input("Choose:")
        if choice == "1":
            trip.handle_add_friend()
        elif choice == "3":
            pass
        elif choice == "0":
            break



main()


