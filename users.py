from flask import Flask, Blueprint, request,jsonify
from db import get_connection
users_bp=Blueprint("users",__name__)

#adding user 
@users_bp.route("",methods=["POST"])
def add_user():
    data=request.get_json()
    user_id=data.get("user_id")
    user_name=data.get("user_name")
    phno=data.get("phno")
    conn=get_connection()
    curr=conn.cursor()
    query="Insert into users(user_id,user_name,phno)values(%s,%s,%s)"
    curr.execute(query,(user_id,user_name,phno))
    conn.commit()
    curr.close()
    conn.close()
    return jsonify({"message":"user added successfully"})

#fetching users 
@users_bp.route("",methods=["GET"])
def user_details():
    conn=get_connection()
    curr=conn.cursor()
    query="select * from users"
    curr.execute(query)
    rows=curr.fetchall()
    conn.close()
    curr.close()
    return jsonify(rows)
 
#fetching single user
@users_bp.route("/<int:user_id>",methods=["GET"])
def single_user(user_id):
    conn=get_connection()
    curr=conn.cursor()
    query=("select * from users where user_id=%s")
    curr.execute(query,(user_id,))
    row=curr.fetchone()
    curr.close()
    conn.close()
    return jsonify(row)

