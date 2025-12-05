from flask import Flask,request,jsonify,Blueprint
from db import get_connection
app=Flask(__name__)
bookings_bp=Blueprint("bookings",__name__)
@bookings_bp.route("",methods=["POST"])
def add_bookings():
    data=request.get_json()
    booking_id=data.get("booking_id")
    trip_id=data.get("trip_id")
    conn=get_connection()
    curr=conn.cursor()
    query="insert into bookings(booking_id,trip_id)values(%s,%s)"
    curr.execute(query,(booking_id,trip_id,))
    conn.commit()
    conn.close()
    curr.close()
    return jsonify({"message":"booking details added successfully!"})
@bookings_bp.route("",methods=["GET"])
def booking_details():
    conn=get_connection()
    curr=conn.cursor()
    query="select * from bookings"
    curr.execute(query)
    rows=curr.fetchall()
    conn.close()
    curr.close()
    return jsonify(rows)
@bookings_bp.route("/<int:booking_id>",methods=["GET"])
def single_booking(booking_id):
    conn=get_connection()
    curr=conn.cursor()
    query="select * from bookings where booking_id=%s"
    curr.execute(query,(booking_id,))
    row=curr.fetchone()
    conn.close()
    curr.close()
    return jsonify(row)