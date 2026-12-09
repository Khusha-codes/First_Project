from DAO.hotel import hotel_dao
from Model.hotel import customer, booking
from datetime import datetime

class HotelService:

    def __init__(self):
        self.dao = hotel_dao()

    def check_id(self,cust_id):
        return self.dao.id_check(cust_id)

    def create_customer(self, id, name, cont, email, city, address):
        try:
            id = int(id)
            if id <= 0:
                print("Customer ID must be positive.")
                return False
            if not name.strip():
                print("Customer name cannot be empty.")
                return False
            if not cont.isdigit() or len(cont) != 10:
                print("Enter a valid 10-digit contact number.")
                return False
            if "@" not in email or "." not in email:
                print("Enter a valid email address.")
                return False
            if not city.strip() or not address.strip():
                print("City and address cannot be empty.")
                return False
            id = self.check_id(id)
            if id:
                print("ID already exist")
                return False
            cust = customer(id, name, cont, email, city, address)
            msg = self.dao.add_Customer(cust)
            print(msg)
            print("Account created successfully.")
            return True
        except ValueError:
            print("Customer ID must be numeric.")
            return False
        except Exception as e:
            return False, str(e)

    def room_availability(self, check_in, check_out, guests):
        # print("alli baba 40 chor")
        # try:
            check_in = datetime.strptime(check_in, "%Y-%m-%d").date()
            check_out = datetime.strptime(check_out, "%Y-%m-%d").date()
            guests = int(guests)
            if check_in < datetime.today().date():
                print("Check-in date cannot be in the past.")
                return False
            if check_out <= check_in:
                print("Check-out date must be after check-in date.")
                return False
            if guests <= 0:
                print("Number of guests must be positive.")
                return False
            rooms = self.dao.get_available_rooms(check_in, check_out, guests)
            if not rooms:
                print("No room match your requirement")
                return False
            return rooms
        # except ValueError:
        #     return False, "Invalid date or guest information."
        # except Exception as e:
        #     return False, str(e)

    def book_room(self,cust_id, room_id, check_in, check_out, guests):
        # try:
            cust_id = int(cust_id)
            room_id = int(room_id)
            guests = int(guests)
            result = self.room_availability(check_in, check_out, guests)
            room_ids = [room[0] for room in result]
            if room_id not in room_ids:
                return False, "Selected room is not available."
            check_in = datetime.strptime(check_in, "%Y-%m-%d").date()
            check_out = datetime.strptime(check_out, "%Y-%m-%d").date()
            res_id = self.dao.get_next_reservation_id()
            new_booking = booking(res_id, cust_id, room_id,check_in, check_out, guests)
            self.dao.add_booking(new_booking)
            return True, f"Room booked successfully. Reservation ID: {res_id}"
        # except ValueError:
        #     return False, "Invalid booking details."
        # except Exception as e:
        #     return False, str(e)

    def get_services(self):
       services = self.dao.get_services()
       for service in services:
          print("Service ID  :",service[0])
          print("Service     :",service[1])
          print("Charges     :",service[2])
          print("Description :",service[3])
          print("Status      :",service[4])
          print("=========================")

    def add_services(self,cust_id, service_id):
        services = self.dao.get_services()
        for service in services:
            if int(service[0]) == int(service_id):
                self.dao.add_service_order(cust_id,service_id)
                return True
        else:
            print("Inter valid service ID")

    def bill(self,cust_id):
        booking,charges = self.dao.room_bill(cust_id)
        if booking :
            day = booking[5]-booking[4]
            print("Room charges p/d =",charges,"x",day)
            print("                 =",charges*day.days,"Rs")
            lst = self.dao.service_bill(cust_id)
            if lst:
                print("Service Charge   =",sum(lst),"Rs")
            else:
                print("No Service Charges.")
            print("Total            =",charges*day.days + sum(lst),"Rs")
            return
        return
            


        