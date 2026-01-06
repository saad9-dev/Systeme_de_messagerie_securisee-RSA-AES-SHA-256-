# 🔐Mini-Projet 2 : Systeme de messagerie securisee (RSA + AES + SHA-256)

A **modern secure chat application** built with **Python and Tkinter**,
demonstrating **hybrid cryptography** by combining **AES symmetric
encryption**, **RSA digital signatures**, and **SHA-256 hashing** in a
user-friendly graphical interface.

This project is designed for **educational purposes** in **cryptography,
cybersecurity, and secure communications**.

------------------------------------------------------------------------

## 🚀 Features

-   🧑‍🤝‍🧑 Two simulated users (**Alice & Bob**)
-   🔑 **RSA-2048** key pair generation for each user
-   🔏 **AES-256-CBC** encryption for message confidentiality
-   ✍️ **RSA-PSS digital signatures** for message authenticity
-   🔍 **SHA-256 hashing** for integrity verification
-   📄 Automatic export of **public keys (PEM format)**
-   📊 Real-time **crypto dashboard**
-   🖥️ Modern **Tkinter GUI**
-   ✅ Signature verification on received messages

------------------------------------------------------------------------

## 🧠 Cryptographic Architecture

  Component           Algorithm Used
  ------------------- --------------------
  Symmetric Crypto    AES-256-CBC
  Asymmetric Crypto   RSA 2048-bit (PSS)
  Hash Function       SHA-256
  Padding (AES)       PKCS7-like padding

**Workflow:** 1. Message is hashed using SHA-256\
2. Hash is signed with RSA private key\
3. Message is encrypted using AES-256\
4. Receiver verifies RSA signature and integrity

------------------------------------------------------------------------

## 🖥️ User Interface

-   **Sidebar (Crypto Dashboard)**
    -   Encryption mode
    -   Active session
    -   AES key & IV (demo view)
    -   PEM key inspection
-   **Chat Area**
    -   Real-time secure messaging
    -   Message verification status
    -   User switching (Alice ↔ Bob)

------------------------------------------------------------------------

## 📂 Project Structure

    .
    ├── mini_project_2.py
    ├── alice_public.pem
    ├── bob_public.pem
    ├── README.md

------------------------------------------------------------------------

## ⚙️ Requirements

-   Python **3.9+**
-   Required libraries:

``` bash
pip install cryptography
```

Tkinter is included by default with standard Python installations.

------------------------------------------------------------------------

## ▶️ How to Run

``` bash
python mini_project_2.py
```

The application will: - Generate RSA key pairs - Export public keys as
PEM files - Launch the secure chat interface

------------------------------------------------------------------------

## 🎯 Educational Objectives

This project demonstrates: - Hybrid encryption systems - Secure key
management concepts - Digital signatures and verification - GUI-based
cryptography applications - Secure messaging fundamentals

------------------------------------------------------------------------

## ⚠️ Disclaimer

This application is intended **for learning and demonstration only**.\
It is **not production-ready** and should not be used for real-world
secure communications.

------------------------------------------------------------------------

## 👨‍💻 Author

**Saad lakzit & omar chouhani**\
Cybersecurity & Networking Engineering Student\
Interested in Cryptography, Secure Systems, and Python Development

------------------------------------------------------------------------

## ⭐ Future Improvements

-   Secure key exchange (Diffie-Hellman / ECDH)
-   Per-message IV generation
-   Encrypted message storage
-   Network-based communication
-   Post-quantum cryptography algorithms
