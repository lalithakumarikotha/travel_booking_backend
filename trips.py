from flask import Flask , request,Blueprint, jsonify
from db import get_connection
app=Flask(__name__)
trips_bp=Blueprint("trips",__name__)
@trips_bp.route("",methods=["POST"])
def add_trips():
    data=request.get_json()
    trip_id=data.get("trip_id")
    source=data.get("source")
    destination=data.get("destination")
    price=data.get("price")
    conn=get_connection()
    curr=conn.cursor()
    query="insert into trips(trip_id,source,destination,price)values(%s,%s,%s,%s)"
    curr.execute(query,(trip_id,source,destination,price))
    conn.commit()
    conn.close()
    curr.close()
    return jsonify({"message":"trip details added successfully!"})
@trips_bp.route("",methods=["GET"])
def trip_details():
    conn=get_connection()
    curr=conn.cursor()
    query="select * from trips"
    curr.execute(query)
    rows=curr.fetchall()
    conn.close()
    curr.close()
    return jsonify(rows)
@trips_bp.route("/<int:trip_id>",methods=["GET"])
def single_trip(trip_id):
    conn=get_connection()
    curr=conn.cursor()
    query="select * from trips where trip_id=%s"
    curr.execute(query,(trip_id,))
    row=curr.fetchone()
    conn.close()
    curr.close()
    return jsonify(row)