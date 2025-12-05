from flask import Flask, request
from routes.users import users_bp
from routes.trips import trips_bp
from routes.bookings import bookings_bp
app=Flask(__name__)
app.register_blueprint(users_bp,url_prefix="/users")
app.register_blueprint(trips_bp,url_prefix="/trips")
app.register_blueprint(bookings_bp,url_prefix="/bookings")
@app.route("/")
def home():
    return "**TRAVEL BOOKING PLATFORM!**"
if __name__=="__main__":
    app.run(debug=True)
    
