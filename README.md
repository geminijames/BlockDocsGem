Blockchain-based Decentralized File Sharing System using IPFS

A secure blockchain-based file sharing system that uses IPFS for decentralized storage and AES encryption for file security.
Users can upload encrypted files to IPFS, store file hashes on a blockchain, and securely retrieve them using a hash + secret key.

Features

🔐 AES-encrypted file upload

🌐 Decentralized storage using IPFS

⛓️ Lightweight blockchain to store file hashes

🔄 Secure file download using hash + key

🧩 Socket-based blockchain node synchronization

🖥️ Web-based UI using Flask & Bootstrap

Project Structure
Blockchain-based-Decentralized-File-Sharing-System-using-IPFS/
│
├── client_server_1/        # Client node (Frontend + Upload/Download)
│   ├── server.py
│   ├── blockchain.py
│   ├── my_constants.py
│   ├── templates/
│   ├── static/
│   ├── uploads/
│   └── downloads/
│
├── main_server/            # Main blockchain server
│   ├── server.py
│   ├── blockchain.py
│   ├── my_constants.py
│   └── venv/
│
├── .gitignore
├── README.md
└── requirements.txt

System Requirements
Software
Component	Version
OS	Windows 10 / 11
Python	3.9 – 3.11 (recommended: 3.10)
IPFS (Kubo)	v0.7.0
Browser	Chrome / Edge
Required Python Packages

Install using:

pip install flask flask-socketio requests pyAesCrypt ipfshttpclient


Or create requirements.txt:

flask
flask-socketio
requests
pyAesCrypt
ipfshttpclient

IPFS Installation (IMPORTANT)
Step 1: Download IPFS v0.7.0 (Windows)

👉 Direct download (Windows 64-bit)
https://dist.ipfs.tech/go-ipfs/v0.7.0/go-ipfs_v0.7.0_windows-amd64.zip

Step 2: Setup IPFS

Extract the ZIP file

Copy ipfs.exe

Paste it into:

C:\Windows\System32


Verify:

ipfs --version


Expected output:

ipfs version 0.7.0

Step 3: Initialize IPFS
ipfs init

Step 4: Start IPFS Daemon
ipfs daemon


⚠️ Keep this terminal open while running the project.

Project Configuration (Already Fixed)
my_constants.py (client_server_1 & main_server)

Paths are set dynamically and work on Windows:

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
DOWNLOAD_FOLDER = os.path.join(BASE_DIR, "downloads")


IPFS connection:

ipfshttpclient.connect("/ip4/127.0.0.1/tcp/5001")

How to Run the Project (Step-by-Step)
Step 1: Start IPFS
ipfs daemon

Step 2: Run Main Blockchain Server
cd main_server
python server.py


Runs on:

http://127.0.0.1:5111

Step 3: Run Client Server

Open new terminal:

cd client_server_1
python server.py


Runs on:

http://127.0.0.1:5113

How to Use the Application

Open browser:

http://127.0.0.1:5113


Click Connect to Blockchain

Upload file:

Sender name

Receiver name

Secret key

File

Copy generated file hash

Download using:

File hash

Same secret key

Known Fixes Applied

✔ IPFS version mismatch fixed
✔ Internal Server Error resolved
✔ Blockchain sync bug fixed
✔ Download error (is_chain_replaced) fixed
✔ Team section UI customized
✔ Local IPFS instead of Infura

Security Notes

Files are AES-encrypted before IPFS upload

Blockchain stores only the hash, not the file

File access requires:

File Hash

Secret Key

Future Enhancements

User authentication

Multiple client nodes

File history per user

UI improvements

Cloud IPFS support (Pinata)

Credits

IPFS (InterPlanetary File System)

Flask

Blockchain concepts

AES Encryption

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'yourgmail@gmail.com'# here use mail to send mail to others
app.config['MAIL_PASSWORD'] = 'your_app_password'# create 16 digit app password and upload
app.config['MAIL_SENDER'] = 'yourgmail@gmail.com'

app.config['GROUP_EMAILS'] = {
    "student": ["student@gmail.com"],
    "professor": ["professor@gmail.com"]
}
