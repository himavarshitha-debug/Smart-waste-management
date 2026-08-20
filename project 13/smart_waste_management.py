# Smart Waste Management System

bins = []

def add_bin():
    bin_id = input("Enter Bin ID: ")
    location = input("Enter Bin Location: ")
    waste_type = input("Enter Waste Type (Dry/Wet/Mixed): ")
    fill_level = float(input("Enter Current Fill Level (%): "))

    if fill_level < 0 or fill_level > 100:
        print("Invalid fill level. Enter a value between 0 and 100.")
        return

    bin_data = {
        "id": bin_id,
        "location": location,
        "type": waste_type,
        "fill": fill_level
    }

    bins.append(bin_data)
    print("Bin added successfully.")


def view_bins():
    if len(bins) == 0:
        print("No bins available.")
        return

    print("\n----- BIN DETAILS -----")

    for b in bins:
        if b["fill"] >= 90:
            status = "COLLECTION REQUIRED"
        elif b["fill"] >= 70:
            status = "ALMOST FULL"
        else:
            status = "NORMAL"

        print("Bin ID      :", b["id"])
        print("Location    :", b["location"])
        print("Waste Type  :", b["type"])
        print("Fill Level  :", b["fill"], "%")
        print("Status      :", status)
        print("------------------------")


def update_fill_level():
    bin_id = input("Enter Bin ID: ")

    for b in bins:
        if b["id"] == bin_id:
            new_level = float(input("Enter new fill level (%): "))

            if new_level < 0 or new_level > 100:
                print("Invalid fill level.")
                return

            b["fill"] = new_level
            print("Fill level updated successfully.")
            return

    print("Bin not found.")


def check_alerts():
    found = False

    print("\n----- WASTE COLLECTION ALERTS -----")

    for b in bins:
        if b["fill"] >= 90:
            print("ALERT!")
            print("Bin ID :", b["id"])
            print("Location :", b["location"])
            print("Fill Level :", b["fill"], "%")
            print("Collection is required.")
            print("------------------------")
            found = True

    if not found:
        print("No bins currently require collection.")


def record_collection():
    bin_id = input("Enter Bin ID: ")

    for b in bins:
        if b["id"] == bin_id:

            if b["fill"] < 90:
                print("This bin does not currently require collection.")
                return

            print("Waste collected successfully.")
            print("Collected Waste Type:", b["type"])
            print("Previous Fill Level:", b["fill"], "%")

            b["fill"] = 0

            print("Bin fill level reset to 0%.")
            return

    print("Bin not found.")


def main():
    while True:
        print("\n===================================")
        print("   SMART WASTE MANAGEMENT SYSTEM")
        print("===================================")
        print("1. Add Waste Bin")
        print("2. View All Bins")
        print("3. Update Fill Level")
        print("4. Check Collection Alerts")
        print("5. Record Waste Collection")
        print("6. Exit")
        print("===================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_bin()

        elif choice == "2":
            view_bins()

        elif choice == "3":
            update_fill_level()

        elif choice == "4":
            check_alerts()

        elif choice == "5":
            record_collection()

        elif choice == "6":
            print("Thank you for using Smart Waste Management System.")
            break

        else:
            print("Invalid choice. Please try again.")


main()