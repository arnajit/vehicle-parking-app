from flask import current_app as app, jsonify, request, abort
from flask import send_from_directory
from .models import User,ParkinglotDetail, ParkingSpot, Reservation
from .database import db
from flask_jwt_extended import create_access_token, current_user, jwt_required 
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from celery.result import AsyncResult
from .task import csv_report, monthly_parking_report, notify_new_parking_lot

#role required decorator
def role_required(required_role):
    def wrapper(fn):
        @wraps(fn)
        @jwt_required()
        def decorator(*args, **kwargs):
            if current_user.role != required_role:
                return jsonify(msg="Access denied: insufficient role"), 403
            return fn(*args, **kwargs)
        return decorator
    return wrapper

# login api route 
@app.route("/api/login", methods=["POST"])
def login():
    email = request.json.get("email", None)
    password = request.json.get("password", None)

    user = User.query.filter_by(email=email).one_or_none() # .first()
    if not user or not check_password_hash(user.password, password):
        return jsonify(message = "Wrong email or password"), 401

    # Notice that we are passing in the actual sqlalchemy user object here
    access_token = create_access_token(identity=user) # "user" is object
    return jsonify({
        "access_token":access_token,
        "role": user.role,
        "fullname":user.fullname,
        "usrid":user.id
    })

# register api route 
@app.route("/api/register", methods=["POST"])
def register():
    data = request.json

    fullname = data.get("fullname")
    email = data.get("email")
    password = data.get("password")
    phone = data.get("phone")
    address = data.get("address")
    pincode = data.get("pincode")

    # Check missing fields
    if not all([fullname, email, password, phone, address, pincode]):
        return jsonify({"message": "All fields are required"}), 400

    # Check if email already exists
    if User.query.filter_by(email=email).first():
        return jsonify({"message": "User already exists"}), 400

    # Check if phone already exists
    if User.query.filter_by(phone=phone).first():
        return jsonify({"message": "Phone number already registered"}), 400

    # Create user (role defaults to user)
    user = User(
        fullname=fullname,
        email=email,
        password=generate_password_hash(password),
        phone=phone,
        address=address,
        pincode=pincode
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User added successfully"}), 201


#dashboard admin and user
# @app.route("/api/dashboard")
# @jwt_required()
# def dashboard():
#     if current_user.role == "admin":
#         users = len(User.query.filter_by(role = "user").all())
#         lots = ParkinglotDetail.query.all()
#         all_lots_json = []
#         for lot in lots:
#             all_lots_json.append({
#                 "id": lot.id,
#                 "location": lot.location,
#                 "price": lot.price,
#                 "max_spots": lot.max_spots,
#                 "occupied_spots": ParkingSpot.query.filter_by(lot_id=lot.id, status="O").count(),
#                 "available_spots": ParkingSpot.query.filter_by(lot_id=lot.id, status="A").count()
#             })
#         return jsonify({
#             "role": current_user.role,
#             "admin_name": current_user.email,
#             "users": users,
#             "parking_lots": all_lots_json
#         })
#     else:
#         return jsonify({
#             "role":current_user.role,
#             "message":"Welome to user dashboard"
#         })


@app.route("/api/dashboard")
@jwt_required()
def dashboard():
    if current_user.role == "admin":

        total_users = User.query.filter_by(role="user").count()
        lots = ParkinglotDetail.query.all()

        parking_lots_list = []

        for lot in lots:
            spots = ParkingSpot.query.filter_by(lot_id=lot.id).all()

            occupied = sum(1 for s in spots if s.status == "O")
            reserved = sum(1 for s in spots if s.status == "R")
            available = sum(1 for s in spots if s.status == "A")

            parking_lots_list.append({
                "id": lot.id,
                "location": lot.location,
                "price": lot.price,
                "max_spots": lot.max_spots,

                # send counts
                "occupied_spots": occupied,
                "reserved_spots": reserved,
                "available_spots": available,

                # send full grid
                "spots": [
                    {
                        "spot_id": s.id,
                        "status": s.status
                    }
                    for s in spots
                ]
            })

        return jsonify({
            "role": "admin",
            "admin_name": current_user.email,
            "total_users": total_users,
            "parking_lots": parking_lots_list
        })

    return jsonify({
        "role": "user",
        "message": "Welcome to user dashboard"
    })












#=====================admin apis=====================
@app.route("/api/add_parkinglot", methods=["POST"])
@role_required("admin")
def add_parkinglot():
    data = request.json

    location = data.get("location")
    address = data.get("address")
    pincode = data.get("pincode")
    price = data.get("price")
    max_spots = data.get("max_spots")

    # Validate required fields
    if not all([location, address, pincode, price, max_spots]):
        return jsonify({"message": "All fields are required"}), 400

    price = float(price)
    max_spots = int(max_spots)

    # Check if lot already exists
    existing = ParkinglotDetail.query.filter_by(location=location, pincode=pincode).first()
    if existing:
        return jsonify({"message": "Parking lot already exists"}), 400

    # Create parking lot
    lot = ParkinglotDetail(
        location=location,
        address=address,
        pincode=pincode,
        price=price,
        max_spots=max_spots
    )

    db.session.add(lot)
    db.session.flush()         # lot.id available

    # Create parking spots
    for _ in range(max_spots):
        spot = ParkingSpot(lot_id=lot.id, status="A")
        db.session.add(spot)

    # Commit everything
    db.session.commit()

    notify_new_parking_lot(location, pincode)

    return jsonify({
        "message": "Parking lot and spots created successfully",
        "lot_id": lot.id
    }), 201


# getting an parking lot details
@app.route("/api/parkinglot/<int:lot_id>", methods=["GET"])
@role_required("admin")
def get_parkinglot(lot_id):
    lot = ParkinglotDetail.query.get(lot_id)

    if not lot:
        return jsonify({"message": "Parking lot not found"}), 404

    return jsonify({
        "location": lot.location,
        "address": lot.address,
        "pincode": lot.pincode,
        "price": lot.price,
        "max_spots": lot.max_spots
    }), 200


#updating the parking lot details
@app.route("/api/edit_parkinglot/<int:lot_id>", methods=["PUT"])
@role_required("admin")
def edit_parkinglot(lot_id):
    data = request.json

    lot = ParkinglotDetail.query.get(lot_id)
    if not lot:
        return jsonify({"message": "Parking lot not found"}), 404

    location = data.get("location")
    address = data.get("address")
    pincode = data.get("pincode")
    price = float(data.get("price"))
    new_max_spots = int(data.get("max_spots"))

    if not all([location, address, pincode, price, new_max_spots]):
        return jsonify({"message": "All fields are required"}), 400

    # Avoiding dupli lots
    exists = ParkinglotDetail.query.filter(ParkinglotDetail.id != lot_id, ParkinglotDetail.location == location,ParkinglotDetail.pincode == pincode).first()

    if exists:
        return jsonify({"message": "Another lot with same name and pincode exists"}), 400

    old_max = lot.max_spots

    lot.location = location
    lot.address = address
    lot.pincode = pincode
    lot.price = price
    lot.max_spots = new_max_spots

    # If increasing spotsthn  create additional spots
    if new_max_spots > old_max:
        extra = new_max_spots - old_max
        for _ in range(extra):
            new_spot = ParkingSpot(lot_id=lot.id, status="A")
            db.session.add(new_spot)

    # If decreasing, do not delete spots
    elif new_max_spots < old_max:
        return jsonify({"message":"Reduce spots from dashboard !"})

    db.session.commit()

    return jsonify({"message": "Parking lot updated successfully"}), 200

#deleting the parking lot
@app.route("/api/delete_lot/<int:lot_id>", methods=["DELETE"])
@role_required("admin")
def delete_lot(lot_id):
    # Get lot
    lot_detail = ParkinglotDetail.query.get(lot_id)
    if not lot_detail:
        return jsonify({"message": "Parking lot not found"}), 404

    # Check
    blocked_spot = ParkingSpot.query.filter(ParkingSpot.lot_id == lot_id,ParkingSpot.status.in_(["O", "R"])).first()

    if blocked_spot:
        return jsonify({
            "message": "Cannot delete this lot because some spots are reserved or occupied"
        }), 400

    db.session.delete(lot_detail)  
    db.session.commit()

    return jsonify({"message": "Parking lot and its spots deleted successfully"}), 200




# spot details
@app.route("/api/spot_details/<int:spot_id>", methods=["GET"])
@jwt_required()
@role_required("admin")
def get_spot_details(spot_id):

    spot = ParkingSpot.query.get(spot_id)

    if not spot:
        return jsonify({"message": "Spot not found"}), 404

    # ALWAYS return these
    response = {
        "spot_id": spot.id,
        "current_status": spot.status   # <--- Always shows A / R / O
    }

    # CASE 1 → AVAILABLE
    if spot.status == "A":
        response["message"] = "Spot is available"
        return jsonify(response), 200

    # CASE 2 → RESERVED or ACTIVE
    reservation = Reservation.query.filter(
        Reservation.spot_id == spot.id,
        Reservation.status.in_(["reserved", "active"])
    ).first()

    if not reservation:
        # If status says not A but no reservation, return mismatch info
        response["message"] = "Spot status is not available, but no reservation found"
        return jsonify(response), 200

    # COMMON FIELDS
    response.update({
        "customer_id": reservation.user_id,
        "vehicle_number": reservation.vehicle_number,
        "reservation_status": reservation.status,
        "lot_location": spot.lot.location
    })

    # RESERVED → vehicle not arrived
    if reservation.status == "reserved":
        response["message"] = "Spot is reserved but vehicle has not arrived yet"
        response["time_in"] = None
        response["estimated_cost"] = 0
        return jsonify(response), 200

    # ACTIVE → vehicle parked
    if reservation.status == "active":
        time_in = reservation.time_in
        now = datetime.now()

        hours = (now - time_in).total_seconds() / 3600
        cost = round(hours * spot.lot.price, 2)

        response.update({
            "time_in": time_in.isoformat(),
            "hours_parked": round(hours, 2),
            "estimated_cost": cost,
            "message": "Spot is currently occupied"
        })
        return jsonify(response), 200

    # Fallback
    response["message"] = "Unknown spot status"
    return jsonify(response), 400



# deleting the parking spots
@app.route("/api/delete_spot/<int:spot_id>", methods=["DELETE"])
@role_required("admin")
def delete_spot(spot_id):
    spot = ParkingSpot.query.get(spot_id)

    if not spot:
        return jsonify({"message": "Spot not found"}), 404

    # Cannot delete active/reserved spots
    if spot.status in ("O", "R"):
        return jsonify({
            "message": "Cannot delete this spot because it is reserved or occupied"
        }), 400

    db.session.delete(spot)
    db.session.commit()

    return jsonify({"message": "Spot deleted successfully"}), 200


#see all users
@app.route("/api/all_users", methods=["GET"])
@role_required("admin")
def get_all_users():

    registered_users = User.query.filter_by(role="user").all()

    users_data = []
    for user in registered_users:
        users_data.append({
            "id": user.id,
            "email": user.email,
            "fullname": user.fullname,
            "address": user.address,
            "pincode": user.pincode
        })

    return jsonify({
        "total_users": len(users_data),
        "users": users_data
    }), 200


# admin searching
@app.route("/api/admin/search_lots", methods=["GET"])
@role_required("admin")
def admin_search_parking_lots():
    query = request.args.get("query", "").strip()

    if not query:
        return jsonify({"message": "Search query required"}), 400

    # Search by location, address, or pincode
    results = ParkinglotDetail.query.filter(
        (ParkinglotDetail.location.ilike(f"%{query}%")) |
        (ParkinglotDetail.address.ilike(f"%{query}%")) |
        (ParkinglotDetail.pincode.ilike(f"%{query}%"))
    ).all()

    lots = []
    for lot in results:
        available = ParkingSpot.query.filter_by(lot_id=lot.id, status="A").count()

        lots.append({
            "id": lot.id,
            "location": lot.location,
            "address": lot.address,
            "pincode": lot.pincode,
            "price": lot.price,
            "max_spots": lot.max_spots,
            "available_spots": available
        })

    return jsonify({"results": lots}), 200



@app.route("/api/admin_summary", methods=["GET"])
@role_required("admin")
def admin_summary():

    total_lots = ParkinglotDetail.query.count()
    total_spots = ParkingSpot.query.count()
    available_spots = ParkingSpot.query.filter_by(status="A").count()

    total_bookings = Reservation.query.count()
    active = Reservation.query.filter_by(status="active").count()
    completed = Reservation.query.filter_by(status="completed").count()

    return jsonify({
        "total_lots": total_lots,
        "total_spots": total_spots,
        "available_spots": available_spots,
        "total_bookings": total_bookings,
        "active": active,
        "completed": completed
    })













#=====================User apis=====================

@app.route("/api/user/get_user/<int:id>", methods=["GET"])
@role_required("user")
def get_user(id):
    user = User.query.get(id)

    if not user:
        return jsonify({"message": "User not found"}), 404

    return jsonify({
        "id": user.id,
        "fullname": user.fullname,
        "email": user.email,
        "phone": user.phone,
        "address": user.address,
        "pincode": user.pincode
    }), 200



@app.route("/api/user/update_user/<int:id>", methods=["PUT"])
@jwt_required()
@role_required("user")
def update_user(id):

    user = User.query.get(id)

    if not user:
        return jsonify({"message": "User not found"}), 404

    data = request.json

    # Update fields safely
    user.fullname = data.get("fullname", user.fullname)
    user.phone = data.get("phone", user.phone)
    user.address = data.get("address", user.address)
    user.pincode = data.get("pincode", user.pincode)
    # user.email = data.get("email", user.email)

    try:
        db.session.commit()
        return jsonify({"message": "Profile updated successfully!"}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"message": "Database error occurred"}), 500



@app.route("/api/user/history", methods=["GET"])
@role_required("user")
def user_booking_history():

    user_id = current_user.id

    # Fetch latest reservations
    reservations = Reservation.query.filter_by(user_id=user_id).order_by(Reservation.id.desc()).all()  #.limit()

    history = []
    for r in reservations:  
        spot = r.spot
        lot = spot.lot if spot else None

        history.append({
            "reservation_id": r.id,
            "spot_id": spot.id if spot else None,
            "lot_location": lot.location if lot else "(Deleted)",
            "vehicle_number": r.vehicle_number,
            "status": r.status,
            "time_in": r.time_in.isoformat() if r.time_in else None,
            "time_out": r.time_out.isoformat() if r.time_out else None,
        })

    return jsonify({
        "history": history
    }), 200

#searching
@app.route("/api/search_lots", methods=["GET"])
@role_required("user")
def search_parking_lots():
    query = request.args.get("query", "").strip()

    if not query:
        return jsonify({"message": "Search query required"}), 400

    results = ParkinglotDetail.query.filter(
        (ParkinglotDetail.location.ilike(f"%{query}%")) |
        (ParkinglotDetail.pincode.ilike(f"%{query}%"))
    ).all()

    lots = []
    for lot in results:
        available = ParkingSpot.query.filter_by(lot_id=lot.id, status="A").count()
        lots.append({
            "id": lot.id,
            "location": lot.location,
            "address": lot.address,
            "pincode": lot.pincode,
            "price": lot.price,
            "available_spots": available
        })

    return jsonify({"results": lots}), 200




# Get Pre-Booking Details 
@app.route("/api/pre_booking_details/<int:lot_id>", methods=["GET"])
@role_required("user")
def pre_booking_details(lot_id):

    # Get first available spot in this lot
    spot = ParkingSpot.query.filter_by(lot_id=lot_id, status="A").first()

    if not spot:
        return jsonify({"message": "No available spots in this lot"}), 400

    lot = spot.lot
    user_id = current_user.id

    return jsonify({
        "spot_id": spot.id,           # auto assigning 
        "lot_id": lot_id,
        "user_id": user_id,
        "price_per_hour": lot.price,
        "spot_status": spot.status
    }), 200




# For reserving the parking spot in an parking lot
@app.route("/api/reserve_spot", methods=["POST"])
@role_required("user")
def reserve_spot():
    data = request.json
    lot_id = data.get("lot_id")
    spot_id = data.get("spot_id")   # coming from pre-booking
    vehicle_number = data.get("vehicle_number")
    user_id = current_user.id

    if not vehicle_number:
        return jsonify({"message": "Vehicle number required"}), 400

    # Prevent same vehicle booking again
    prv_res = Reservation.query.filter(
        Reservation.vehicle_number == vehicle_number,
        Reservation.status.in_(["reserved", "active"])
    ).first()
    if prv_res:
        return jsonify({"message": "This vehicle already has a reservation"}), 400

    # Fetch that exact spot
    spot = ParkingSpot.query.get(spot_id)

    if not spot or spot.status != "A":
        return jsonify({"message": "Spot is no longer available"}), 400

    # Reserve the spot
    spot.status = "R"

    reservation = Reservation(
        spot_id = spot.id,
        user_id = user_id,
        vehicle_number = vehicle_number,
        status = "reserved"
    )

    db.session.add(reservation)
    db.session.commit()
    return jsonify({"msg": "Spot Reserve successfully"}), 200


    return jsonify({
        "message": "Spot reserved successfully",
        "reservation_id": reservation.id,
        "spot_id": spot.id
    }), 201











# @app.route("/api/reserve_spot", methods=["POST"])
# @role_required("user")
# def reserve_spot():
#     data = request.json
#     lot_id = data.get("lot_id")
#     vehicle_number = data.get("vehicle_number")
#     user_id = current_user.id
#     prv_res = Reservation.query.filter(Reservation.vehicle_number == vehicle_number, Reservation.status.in_(["reserved", "active"])).first()
#     if prv_res:
#         return jsonify({"message": "Already had a spot booked or reserved ! "}), 400

#     if not vehicle_number:
#         return jsonify({"message": "Vehicle number required"}), 400

#     spot = ParkingSpot.query.filter_by(lot_id=lot_id, status="A").first()

#     if not spot:
#         return jsonify({"message": "No available spots"}), 400

#     spot.status = "R"

#     reservation = Reservation(
#         spot_id = spot.id,
#         user_id = user_id,
#         vehicle_number = vehicle_number,
#         status = "reserved"
#     )

#     db.session.add(reservation)
#     db.session.commit()

#     return jsonify({
#         "message": "Spot reserved",
#         "reservation_id": reservation.id,
#         "spot_id": spot.id
#     }), 201


# @app.route("/api/reserve/<int:lot_id>/<int:spot_id>", methods=["POST"])
# @role_required("user")
# def reserve(lot_id, spot_id):
#     # Fetch the parking spot
#     spot = ParkingSpot.query.filter_by(id=spot_id, lot_id=lot_id).one_or_none()

#     # Get lot place from relationship
#     place = spot.lot.location   # gets the parking lot place

#     #Checking if user already had a active reserve or not
#     existing_active_reservation = Reservation.query.filter_by(user_id=current_user.id,status="active").first()
#     if existing_active_reservation:
#         return {
#             "error": "You already have an active reservation. Complete or cancel it first !"
#             }, 400

#     # Check if spot already reserved
#     elif spot.status == 'O':
#         return {"error": "Spot is already occupied"}, 400
    
#     # Create reservation
#     user_id = current_user.id
#     reservation = Reservation(spot_id=spot_id, user_id=user_id)
#     db.session.add(reservation)

#     # Update spot status
#     spot.status = 'O'
#     db.session.commit()

#     return {
#         "message": "Reservation successful",
#         "lot_id": lot_id,
#         "spot_id": spot_id,
#         "place":place
#     }, 201


# # For releasing the booked parking spot
# @app.route("/api/release/<int:lot_id>/<int:spot_id>", methods=["POST"])
# @role_required("user")
# def release(lot_id, spot_id):
#     # fetch the parking spot
#     spot = ParkingSpot.query.filter_by(id=spot_id, lot_id=lot_id).one_or_none()
#     if not spot:
#         return {"error": "Invalid lot or spot ID"}, 404
    
#     # Fetch the active reservation for this user on this spot
#     existing_active_reservation = Reservation.query.filter_by(user_id=current_user.id,status="active", spot_id = spot_id).first()
    
#     if not existing_active_reservation:
#         return {"message": "This spot is not booked by you"}, 403

#     existing_active_reservation.status = "inactive"
#     spot.status = "A"
#     db.session.commit()  
#     return {
#         "message": f"Parking spot {spot.id} has been released successfully"
#     }, 200


# park the vechile (user has arrived)
@app.route("/api/park_spot", methods=["POST"])
@role_required("user")
def park_spot():
    data = request.json
    reservation_id = data.get("reservation_id")

    reservation = Reservation.query.get(reservation_id)

    if not reservation:
        return jsonify({"message": "Reservation not found"}), 404

    if reservation.user_id != current_user.id:
        return jsonify({"message": "Unauthorized"}), 403

    if reservation.status != "reserved":
        return jsonify({"message": "Spot is not reserved yet"}), 400

    reservation.time_in = datetime.now()
    reservation.status = "active"
    reservation.spot.status = "O"

    db.session.commit()

    return jsonify({"message": "Parking started successfully"}), 200



#user release details
@app.route("/api/user_release_details/<int:reservation_id>", methods=["GET"])
@role_required("user")
def user_release_details(reservation_id):

    reservation = Reservation.query.get(reservation_id)

    if not reservation:
        return jsonify({"message": "Reservation not found"}), 404

    if reservation.user_id != current_user.id:
        return jsonify({"message": "Unauthorized"}), 403

    if reservation.status != "active":
        return jsonify({"message": "Parking is not active"}), 400

    spot = reservation.spot
    lot = spot.lot

    now = datetime.now()
    hours = (now - reservation.time_in).total_seconds() / 3600
    cost = round(hours * lot.price, 2)

    return jsonify({
        "reservation_id": reservation_id,
        "spot_id": spot.id,
        "vehicle_number": reservation.vehicle_number,
        "parking_time": reservation.time_in.isoformat(),
        "release_time": now.isoformat(),
        "total_cost": cost,
        "price_per_hour": lot.price
    }), 200



#final release spots
@app.route("/api/user_release_spot", methods=["POST"])
@role_required("user")
def user_release_spot():
    data = request.json
    reservation_id = data.get("reservation_id")

    reservation = Reservation.query.get(reservation_id)

    if not reservation:
        return jsonify({"message": "Reservation not found"}), 404

    if reservation.user_id != current_user.id:
        return jsonify({"message": "Unauthorized"}), 403

    if reservation.status != "active":
        return jsonify({"message": "Parking is not active"}), 400

    reservation.time_out = datetime.now()
    reservation.status = "completed"
    reservation.spot.status = "A"

    db.session.commit()

    return jsonify({"message": "Spot released successfully"}), 200


#summary
@app.route("/api/user_summary")
@role_required("user")
def user_summary():

    user_id = current_user.id

    total_reserved = Reservation.query.filter_by(user_id=user_id, status="reserved").count()
    total_active = Reservation.query.filter_by(user_id=user_id, status="active").count()
    total_completed = Reservation.query.filter_by(user_id=user_id, status="completed").count()

    return {
        "reserved": total_reserved,
        "active": total_active,
        "completed": total_completed
    }


# releasing the parking spot - user leaving
# @app.route("/api/leave_spot", methods=["POST"])
# @role_required("user")
# def leave_spot():
#     data = request.json
#     reservation_id = data.get("reservation_id")

#     reservation = Reservation.query.get(reservation_id)

#     if not reservation:
#         return jsonify({"message": "Reservation not found"}), 404

#     if reservation.user_id != current_user.id:
#         return jsonify({"message": "Unauthorized"}), 403

#     if reservation.status != "active":
#         return jsonify({"message": "Parking is not active"}), 400

#     reservation.time_out = datetime.utcnow()
#     reservation.status = "completed"
#     reservation.spot.status = "A"

#     db.session.commit()

#     return jsonify({"message": "Parking completed successfully"}), 200




#back end jobs
@app.route('/export_csv_user')
@role_required("user")
def export_csv_user():
    user_id = current_user.id   # get the user id
    print(user_id)
    task = csv_report.delay(user_id)   # Tpasses user_id to Celery task
    return {"task_id": task.id}

@app.route('/api/csv_result/<task_id>')
def csv_result(task_id):
    res = AsyncResult(task_id)
    if res.state != "SUCCESS":
        # If the task failed or is pending dont try to send a file
        return jsonify({
            "state": res.state,
            "result": str(res.result) if res.result else None
        }), 500

    filename = res.result  # this should be a string now
    return send_from_directory("static", filename, as_attachment=True)

    # return {
    #     "filename": res.result
    # }
    # return send_from_directory('static', res.result)

@app.route('/api/send_mail')
def send_mail():
    res = monthly_parking_report.delay()
    return { "message": res.result }

    
# @app.route("/onlyadmin")
# @role_required("admin")
# def admin_endpoint():
#         return "only admin is allowed"