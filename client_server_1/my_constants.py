import os
from flask import Flask
from pathlib import Path

# ===============================
# BASE DIRECTORIES (Windows safe)
# ===============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
# User's local Downloads folder (Windows)
DOWNLOAD_FOLDER = str(Path.home() / "Downloads")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
#  0s.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

# ===============================
# FLASK APP CONFIG
# ===============================
app = Flask(__name__)
app.secret_key = "secret_key_change_later"

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['DOWNLOAD_FOLDER'] = DOWNLOAD_FOLDER
app.config['ALLOWED_EXTENSIONS'] = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'}

# ===============================
# BLOCKCHAIN NETWORK CONFIG
# ===============================
app.config['SERVER_IP'] = '127.0.0.1:5111'   # Main blockchain node
app.config['NODE_ADDR'] = {'Host': '127.0.0.1', 'Port': 5113}

app.config['BUFFER_SIZE'] = 64 * 1024
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# ===============================
# IPFS CONFIG (LOCAL)
# ===============================
app.config['IPFS_API'] = "/ip4/127.0.0.1/tcp/5001"

# ===============================
# EMAIL CONFIG (FOR HASH SHARING)
# ===============================
# ⚠️ Use a Gmail App Password (NOT your normal password)

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'tpsoldiers@gmail.com'
app.config['MAIL_PASSWORD'] = 'buanebxgknovyoaz'
app.config['MAIL_SENDER'] = 'tpsoldiers@gmail.com'

# ===============================
# GROUP EMAIL MAPPING
# ===============================
# Can be expanded later (multiple users per group)

app.config['GROUP_EMAILS'] = {
    "professor": [
        "geminiganesh06@gmail.com"
    ],
    "student": [
        "geminijames3431@gmail.com"
    ]
}
