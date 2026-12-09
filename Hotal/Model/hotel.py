from datetime import date
class customer:
    def __init__(self,id,name,cont,email,city,add):
        self.id = id
        self.name = name
        self.cont_no = cont
        self.email = email
        self.city = city
        self.add = add

class booking:
    def __init__(self,res_id,cust_id,room_id,check_in,check_out,guests):
        self.id = res_id
        self.cust_id = cust_id
        self.room_id = room_id
        self.booking_date = date.today()
        self.check_in = check_in
        self.check_out = check_out
        self.guests = guests
        self.status = "Confirmed"

class service:
    def __init__(self,id,name,charges,description):
        self.id = id
        self.name = name
        self.charges = charges
        self.description = description

class staff:
    def __init__(self,id,name,cont,position,salary,experience):
        self.id = id
        self.name = name
        self.cont = cont
        self.position = position
        self.salary = salary
        self.experience = experience

