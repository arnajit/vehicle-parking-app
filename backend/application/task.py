from celery import shared_task 
import csv
from jinja2 import Template
from .mail import send_email
from .models import User, Reservation, ParkinglotDetail, ParkingSpot
from datetime import datetime
import os
import requests
from flask import request
from .database import db

# from string import Template

# task 1 - Download CSV report for user.
# User(client) triggered async job 
#  @shared_task(ignore_results = False, name = "download_csv_report")
# def csv_report(user_id):
#     rev_details = Reservation.query.filter_by(user_id=user_id) # parking details
#     csv_file_name = f"card_{datetime.datetime.now().strftime('%f')}.csv" #card_123456.csv
#     with open(f'static/{csv_file_name}', 'w', newline = "") as csvfile:
#         sr_no = 1
#         bookings_csv = csv.writer(csvfile, delimiter = ',')
#         bookings_csv.writerow(['Sr no.', 'Spot id', 'Lot id', 'Location','Vehicle Number', 'Time In', 'Time Out'])
#         for r in rev_details:
#             this_rev = [sr_no, r.spot_id, r.lotid, r.parking_lot.location,  r.vehicle_number, r.time_in, r.time_out ]
#             bookings_csv.writerow(this_rev)
#             sr_no += 1

#     return csv_file_name

@shared_task(ignore_results=False, name="download_csv_report")
def csv_report(user_id):
    rev_details = Reservation.query.filter_by(user_id=user_id,status="completed").all()

    csv_file_name = f"completed_{datetime.now().strftime('%f')}.csv"

    with open(f"static/{csv_file_name}", "w", newline="") as csvfile:

        sr_no = 1
        bookings_csv = csv.writer(csvfile, delimiter=',')

        bookings_csv.writerow([
            'Sr no.',
            'Spot id',
            'Lot id',
            'Location',
            'Vehicle Number',
            'Time In',
            'Time Out'
        ])

        for r in rev_details:
            # Safeguard: skip if spot or lot missing
            if not r.spot or not r.spot.lot:
                continue
            # spot = r.spot
            lot = r.spot.lot

            this_rev = [sr_no,r.spot_id,lot.id,lot.location,r.vehicle_number,r.time_in,r.time_out]

            bookings_csv.writerow(this_rev)
            sr_no += 1

    return csv_file_name



# task 2 - Monthly report sent via mail 
# scheduled job via crontab 
# @shared_task(ignore_results = False, name = "monthly_report")
# def monthly_report():
#     users = User.query.all()
#     for user in users[1:]:
#         user_data = {}
#         user_data['username'] = user.username
#         user_data['email'] = user.email
#         details = []
#         card_details = UserCardDetail.query.filter_by(attr_name = "status", user_id = user.id)
#         for info in card_details:
#             info_dict = {}
#             info_dict["cardname"] = info.cardname
#             info_dict["status"] = info.attr_val
#             details.append(info_dict)
#         user_data['details'] = details 
#         # till this point you get user data in list of dict form
#         mail_template = """
#         <h3>Dear {{user_data.username}}</h3>
#         <p>Please find the current status of your cards in the table below.</p>
#         <p>Visit our ecard app at http://127.0.0.1:5173 for details.</p>
#         <table>
#             <tr>
#                 <th>Card Name</th>
#                 <th>Status</th>
#             </th>
#             </tr>
#             {% for detail in user_data.details %}
#             <tr>
#                 <td>{{detail.cardname}}</td>
#                 <td>{{detail.status}}</td>
#             </tr>
#             {% endfor %}
#         </table>
#         <h5>Regards<br>
#         <h5>E card V2<br>
#         <h5>IITM BS Degree</h5>
#         """
#         message = Template(mail_template).render(user_data = user_data)
#         # the data is then rendered into a mail body
#         send_email(user.email, subject = "Monthly card detail Report - E card", message = message)
#     return "Monthly reports sent" 

from datetime import datetime
from celery import shared_task

@shared_task(ignore_results=False, name="monthly_parking_report")
def monthly_parking_report():

    now = datetime.now()
    this_month = now.month
    this_year = now.year

    users = User.query.all()

    for user in users:

        monthly_reservations = Reservation.query.filter(
            Reservation.user_id == user.id,
            db.extract('month', Reservation.time_in) == this_month,
            db.extract('year', Reservation.time_in) == this_year
        ).all()

        completed = [r for r in monthly_reservations if r.status == "completed"]

        total_booked = len(monthly_reservations)
        total_completed = len(completed)

        # ---- NEW: Number of unique days parked ----
        parked_days = {
            r.time_in.date() for r in completed if r.time_in is not None
        }
        number_of_days_parked = len(parked_days)

        # Most used lot
        lot_usage = {}
        for r in completed:
            if r.spot and r.spot.lot:
                lot_id = r.spot.lot.id
                lot_usage[lot_id] = lot_usage.get(lot_id, 0) + 1

        if lot_usage:
            top_lot_id = max(lot_usage, key=lot_usage.get)
            lot = ParkinglotDetail.query.get(top_lot_id)
            most_used_lot = f"{lot.location} ({lot_usage[top_lot_id]} times)"
        else:
            most_used_lot = "N/A"

        # Email HTML
        html = f"""
        <h3>Hello {user.fullname},</h3>
        <p>Your parking activity report for this month:</p>

        <table border="1" cellpadding="6">
            <tr><th>Total Bookings</th><td>{total_booked}</td></tr>
            <tr><th>Completed</th><td>{total_completed}</td></tr>
            <tr><th>Number of Days Parked</th><td>{number_of_days_parked}</td></tr>
            <tr><th>Most Used Lot</th><td>{most_used_lot}</td></tr>
        </table>

        <br>
        <p>Thank you for using our Parking System.</p>
        <b>- Parking System Team</b>
        """

        send_email(user.email, "Monthly Parking Report", html)

    return "Monthly parking reports sent"




# user_data = {
#     username: 
#     email:
#     details: [
#         {
#             Cardname:
#             status:
#         }
#     ]
# }

# task 3 - Card generation update sent via G-chat webhook
# Backend(endpoint) triggered async job
@shared_task(ignore_results=False, name="notify_new_parking_lot")
def notify_new_parking_lot(location, pincode):
    message = f"""
A new parking lot is now available near you.

-Location: {location}  
-Pincode: {pincode}

You can now check availability and book your spot using the Parking System app.

Happy Parking! 
    """

    url = os.getenv("GCHAT_WEBHOOK_URL")
    if not url:
        print("GCHAT_WEBHOOK_URL not set, skipping Google Chat notification")
        return "Notification skipped"

    response = requests.post(url, json={"text": message})
    print("Google Chat status:", response.status_code)

    return "Notification sent to admin"

#  res = generate_msg.delay(detail.bearer.username, cardname)
#     return {
#         "message": f"{cardname} card created for user: {user_id}",
#         "key": key
#     }
# requests.<method>(url, json = {})
