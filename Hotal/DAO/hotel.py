from Database.Connection import connection
from Model.hotel import customer,service,staff,booking

class hotel_dao:
    def __init__(self):
        db = connection()
        self.conn = db.connect()
        self.cursor = self.conn.cursor()

    def get_available_rooms(self,check_in,chek_out,guests):
        q = "select * from room where capacity <= %s and room_id not in(select room_id from room_booking where check_in <= %s and check_out >= %s)"
        data = (guests,check_in,chek_out)
        self.cursor.execute(q,data)
        return self.cursor.fetchall()

    def id_check(self,id):
        self.cursor.execute("select cust_id from customer")
        rows = self.cursor.fetchall()
        lst  = []
        for row in rows:
            lst.append(row[0])
        if id in lst:
            return True
        return False

    def add_Customer(self,costomer):
        print("urdiii baba")
        query = "insert into customer value(%s,%s,%s,%s,%s,%s)"
        data = (costomer.id,costomer.name,costomer.cont_no,costomer.email,costomer.city,costomer.add)
        print("everything under control")
        self.cursor.execute(query,data)
        print("tu ki jane pyar mera")
        self.conn.commit()
        return "Done"

    def add_booking(self,booking):
        query = "insert into room_booking value(%s,%s,%s,%s,%s,%s,%s,%s)"
        data = (booking.id,booking.cust_id,booking.room_id,booking.booking_date,booking.check_in,booking.check_out,booking.guests,booking.status)
        self.cursor.execute(query,data)
        self.conn.commit()
        return True
    
    def get_next_reservation_id(self):
            self.cursor.execute("SELECT COALESCE(MAX(reservation_id), 1000) + 1 FROM room_booking")
            return self.cursor.fetchone()[0]

    def booking(self):
        self.cursor.execute("select * from room")

    def get_customer(self, cust_id):
        query = "SELECT * FROM customer WHERE cust_id = %s"
        self.cursor.execute(query, (cust_id,))
        return self.cursor.fetchone()

    def get_services(self):
        self.cursor.execute("SELECT * FROM service WHERE status = 'Active'")
        return self.cursor.fetchall()

    def add_service_order(self, cust_id, service_id):
        order_id = self.get_next_order_id()
        query = "insert into service_order values(%s,%s,%s)"
        self.cursor.execute(query, (order_id, cust_id, service_id))
        self.conn.commit()
        return True

    def get_next_order_id(self):
        self.cursor.execute("SELECT COALESCE(MAX(order_id), 7000) + 1 FROM service_order")
        return self.cursor.fetchone()[0]

    def room_bill(self,cust_id):
        self.cursor.execute(("select * from room_booking where customer_id = %s"),(cust_id,))
        booking = list(self.cursor.fetchone())
        if not booking:
            print("No pandding bills")
            return False
        self.cursor.execute(("select charges from room where room_id = %s"),(booking[2],))
        charges = self.cursor.fetchone()
        return (booking, charges[0])

    def service_bill(self,cust_id):
        self.cursor.execute(("select service_id from service_order where customer_id = %s"),(cust_id,))
        rows = self.cursor.fetchall()
        lst = []
        for row in rows:
            self.cursor.execute(("select service_charges from service where service_id = %s"),row)
            bill = self.cursor.fetchall()
            for charge in bill:
                lst.append(charge[0])
        return lst
        


    
    def end(self):
        self.conn.close()
        self.cursor.close()