from flask import Flask, request
import psycopg2
def get_connection():
    conn=psycopg2.connect(
        host="localhost",
        database="travel_backend",
        password="1234",
        user="postgres",
        port="5432"
    )
    return conn
