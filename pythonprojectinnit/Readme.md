# 🏨 Hotel Management System (Flask + MySQL)

A simple web-based **Hotel Management System** built using **Flask** and **MySQL**.  
This application allows hotel staff to manage **rooms**, **bookings**, and update room statuses easily.

---

## ✨ Features

- View all current **bookings**.
- List all **rooms** with their status and prices.
- **Book** available rooms.
- **Update room status** (Vacant, Booked, etc.).
- **Initialize database tables** from the app.

---

## 🛠 Tech Stack

- **Backend:** Python, Flask  
- **Database:** MySQL  
- **Frontend:** HTML (via Flask templates)

---

## 📂 Project Structure

hotel-management-system
│
├── app.py # Main Flask Application
├── templates/ # HTML Templates
│ ├── index.html
│ ├── rooms.html
│ └── booking.html
├── static/ # Static Files
│ ├── css
│ ├── js
└── README.md

## ⚙️ Installation & Setup

1️⃣ **Clone the repository**
```bash
git clone https://github.com/your-username/hotel-management-system.git
cd hotel-management-system
```

2️⃣ **Install dependencies**
```bash
pip install flask mysql-connector-python
```

3️⃣ **Configure MySQL Database**
- Create a database named `hotel_management`
- Update your MySQL credentials in `app.py`:
```python
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",
    database="hotel_management"
)
```

4️⃣ **Initialize the Database Tables**
- Run the Flask app:
```bash
python app.py
```
- Visit:
```
http://127.0.0.1:5000/init_db
```

5️⃣ **Run the Application**
```bash
python app.py
```
Open in your browser:
```
http://127.0.0.1:5000
```

---

## 🔮 Future Enhancements

- 🔐 Staff login & authentication  
- 🔍 Search & filter bookings  
- 🎨 Better UI with Bootstrap/TailwindCSS  
- 💳 Payment gateway integration  

---
## 📜 License

This project is licensed under the **MIT License**.  
Feel free to use, modify, and distribute.

---
💡 *If you like this project, don’t forget to ⭐ star the repository on GitHub!*