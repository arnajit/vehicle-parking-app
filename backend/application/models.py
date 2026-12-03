from .database import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    fullname = db.Column(db.Text, nullable = False)
    email = db.Column(db.Text, unique = True, nullable = False)
    password = db.Column(db.Text, nullable = False)
    phone = db.Column(db.String, unique=True, nullable=False)
    address = db.Column(db.String, nullable=False)
    pincode = db.Column(db.String, nullable=False)
    role = db.Column(db.Text, nullable = False, default = "user")
    # card_details = db.relationship("UserCardDetail", backref = "bearer")

class ParkinglotDetail(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    location = db.Column(db.String, nullable = False)
    address = db.Column(db.String, nullable=False)
    pincode = db.Column(db.String, nullable=False)
    price = db.Column(db.Float, nullable=False)
    max_spots = db.Column(db.Integer, nullable = False)
    spots = db.relationship('ParkingSpot', backref='lot',cascade="all, delete-orphan")   #cascade="all,


class ParkingSpot(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    lot_id = db.Column(db.Integer, db.ForeignKey('parkinglot_detail.id'), nullable=False)
    status = db.Column(db.String, default='A')  # 'A' - available, 'O' - occupied, R - Reserved
    reservation = db.relationship('Reservation', backref='spot', uselist=False)

class Reservation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    spot_id = db.Column(db.Integer, db.ForeignKey('parking_spot.id', ondelete="SET NULL") , nullable= True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    vehicle_number = db.Column(db.String, nullable=False)  #"MH12AB1234"
    status = db.Column(db.String, default="active") #reserved, active, completed
    time_in = db.Column(db.DateTime, nullable=True)
    time_out = db.Column(db.DateTime, nullable=True)
    user = db.relationship('User')  