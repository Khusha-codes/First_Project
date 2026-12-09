from Model.hotel import customer
from Service.hotel_service import HotelService
from datetime import date
call = HotelService()

def room_booking(cust_id):
    check_in = input("Enter check-in date (YYYY-MM-DD): ")
    check_out = input("Enter check-out date (YYYY-MM-DD): ")
    guests = input("Enter number of guests: ")
    rooms = call.room_availability(check_in, check_out, guests)
    if rooms:
        room_id = input("\nEnter Room ID to book: ")
        status, message = call.book_room(cust_id, room_id,check_in, check_out, guests)
        print(message)                   
    else:
        ("Room not available as per your requirement")

def room_availability():
    check_in = input("Enter check-in date (YYYY-MM-DD): ")
    check_out = input("Enter check-out date (YYYY-MM-DD): ")
    guests = input("Enter number of guests: ")
    rooms = call.room_availability(check_in,check_out,guests)
    if rooms:
        print("\nAvailable Rooms:")
        for room in rooms:
            print("Room ID :",room[0])
            print("Room No :",room[1])
            print("Type    :",room[2])
            print("Floor No:",room[3])
            print("Capacity:",room[4])
            print("Charges :",room[5])
            print("=================")
    return

def add_service(cust_id):
    service_id = int(input("Enter Service ID: "))
    done = call.add_services(cust_id,service_id)
    if done:
        print("Service added successfully")

def menu(cust_id):
    while True:
        print("""
        ----------- Customer Menu -----------

1. Room Booking
2. Room Availability
3. Services
4. Add Services
5. Bill
6. Logout
""")
        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                room_booking(cust_id)
            case 2:
                room_availability()
            case 3:
                call.get_services()
            case 4:
                add_service(cust_id)
            case 5:
                call.bill(cust_id)
            case 6:
                print("Thank you for visiting")
                break

while True:
    print("Welcome to Hotel Ganesh\n")

    print("""
-----------Menu-----------
1. Create new Account
2.Use Exixtent Account
3.Exit
""")

    n = int(input("Enter your choice: "))

    match n:
        case 1:
            print()
            id = int(input("Enter customer id: "))
            name = input("Enter customer name: ")
            no = input("Contact number: ")
            email = input("Enter email: ")
            city = input("Enter city: ")
            address = input("Enter address: ")
            cust = call.create_customer(id,name,no,email,city,address)
            if cust:
                menu(id)
        case 2:
            print()
            id = int(input("Enter customer id: "))
            check = call.check_id(id)
            if check:
                menu(id)
            else:
                print("ID not found")
        case 3:
            print("Visite Again")
            break

        
                    

            







            
