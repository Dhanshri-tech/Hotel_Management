from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
app = Flask(__name__)
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="ISHAAN05",
    database="hotel_management"
)
cursor = db.cursor()
@app.route('/')
def home():
    cursor.execute('''SELECT bookings.id, bookings.customer_name, rooms.room_number, rooms.status 
                      FROM bookings 
                      JOIN rooms ON bookings.room_id = rooms.id''')
    bookings = cursor.fetchall()
    return render_template('index.html', bookings=bookings)
@app.route('/rooms')
def rooms():
    cursor.execute("SELECT * FROM rooms")
    rooms = cursor.fetchall()
    return render_template('rooms.html', rooms=rooms)
@app.route('/booking')
def booking():
    cursor.execute("SELECT * FROM rooms WHERE status='Vacant'")
    rooms = cursor.fetchall()
    return render_template('booking.html', rooms=rooms)
@app.route('/book', methods=['POST'])
def book_room():
    customer_name = request.form['name']
    room_id = request.form['room_id']
    cursor.execute("UPDATE rooms SET status='Booked' WHERE id=%s", (room_id,))
    cursor.execute("INSERT INTO bookings (customer_name, room_id) VALUES (%s, %s)", (customer_name, room_id))
    db.commit()
    return redirect(url_for('home'))
@app.route('/update_status', methods=['POST'])
def update_status():
    room_id = request.form['room_id']
    new_status = request.form['new_status']
    cursor.execute("UPDATE rooms SET status=%s WHERE id=%s", (new_status, room_id))
    db.commit()
    return redirect(url_for('rooms'))
@app.route('/init_db')
def init_db():
    cursor.execute('''CREATE TABLE IF NOT EXISTS rooms (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        room_number VARCHAR(10),
                        status VARCHAR(20) DEFAULT 'Vacant',
                        price FLOAT)''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS bookings (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        customer_name VARCHAR(100),
                        room_id INT,
                        FOREIGN KEY(room_id) REFERENCES rooms(id))''')

    db.commit()
    return "Database initialized successfully!"
if __name__ == '__main__':
    app.run(debug=True)
