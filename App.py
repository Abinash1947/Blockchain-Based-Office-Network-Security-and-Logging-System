from flask import Flask
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask_login import LoginManager
from flask_login import UserMixin
from flask_login import login_user
from flask_login import login_required
from flask_login import logout_user
from flask_login import current_user
from blockchain import Blockchain
import socket
import threading
import sqlite3
import pyotp
import qrcode
import sys
import os
app = Flask(__name__)
app.secret_key = "superstructure"
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"
class User(UserMixin):
    def __init__(self, id):
        self.id = id
users = {
    "admin": {
        "password": "admin123"
    }
}
otp_secret = pyotp.random_base32()
totp = pyotp.TOTP(otp_secret)
provisioning_uri = totp.provisioning_uri(
    name="admin@office.com",
    issuer_name="Office Blockchain Security"
)
if not os.path.exists("static"):
    os.makedirs("static")
qr = qrcode.make(provisioning_uri)
qr.save("static/qr.png")
@login_manager.user_loader
def load_user(user_id):
    return User(user_id)
blockchain = Blockchain()
blockchain.add_block(
    "Office Security System Started"
)
blockchain.add_block(

    "Blockchain Monitoring Active"
)
conn = sqlite3.connect(
    'office.db',
    check_same_thread=False
)
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    data TEXT,
    hash TEXT
)
''')
conn.commit()
def receive_logs():
    HOST = '0.0.0.0'
    PORT = 514
    sock = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )
    sock.bind((HOST, PORT))
    print("Syslog Server Running...")
    while True:
        data, addr = sock.recvfrom(1024)
        message = data.decode()
        print("Received Log:", message)
        blockchain.add_block(message)
        latest_block = blockchain.get_latest_block()
        cursor.execute(
            "INSERT INTO logs(timestamp, data, hash) VALUES (?, ?, ?)",
            (
                latest_block.timestamp,
                latest_block.data,
                latest_block.hash
            )
        )
        conn.commit()
        print("Saved to Database")
thread = threading.Thread(
    target=receive_logs
)
thread.daemon = True
thread.start()
@app.route('/setup_mfa')
def setup_mfa():
    return render_template(
        'setup_mfa.html'
    )
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        print("LOGIN ATTEMPT")
        if username in users:
            print("USERNAME CORRECT")
            if users[username]['password'] == password:
                print("PASSWORD CORRECT")
                otp = totp.now()
                print("===================================")
                print("YOUR MFA OTP CODE:", otp)
                print("===================================")
                sys.stdout.flush()
                return render_template(
                    'verify.html',
                    username=username
                )
            else:
                print("WRONG PASSWORD")
        else:
            print("WRONG USERNAME")
        return "Invalid Username or Password"
    return render_template('login.html')
@app.route('/verify', methods=['POST'])
def verify():
    username= request.form['username']
    otp = request.form['otp']
    if totp.verify(otp):
        user = User(username)
        login_user(user)
        blockchain.add_block(
            f"User {username} Logged In Successfully"
        )
        return redirect(url_for('home'))
    return "Invalid OTP"
@app.route('/logout')
@login_required
def logout():
    blockchain.add_block(
        f"User {current_user.id} Logged Out"
    )
    logout_user()
    return redirect(url_for('login'))
@app.route('/')
@login_required
def home():
    return render_template(
        'index.html',
        chain=blockchain.chain,
        valid=blockchain.is_chain_valid(),
        user=current_user.id
    )
if __name__ == '__main__':
    app.run(
        debug=True,
        use_reloader=False
    )

