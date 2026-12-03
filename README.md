#  Blockchain-Based Office Network Security and Logging System

**Internship Project | NALCO Systems, Bhubaneswar | May–June 2026**

##  Project Overview

The Blockchain-Based Office Network Security and Logging System is a cybersecurity-focused project designed to improve the security, transparency, and accountability of office network activities.

The project explores the use of blockchain technology to maintain tamper-evident security logs while combining network monitoring, user authentication, and security event tracking.

Its main objective is to help administrators monitor network activities, identify suspicious behavior, and maintain reliable records for security auditing and incident investigation.

##  Problem Statement

Traditional office network logging systems may face challenges such as:

- Unauthorized access to network resources.
- Difficulty identifying suspicious network activities.
- Risk of modification or deletion of security logs.
- Limited transparency in security event tracking.
- Difficulty investigating security incidents.

This project proposes a blockchain-based approach to improve the integrity and traceability of security records.

##  Proposed Solution

The system combines network monitoring, secure authentication, centralized security event collection, and blockchain-based audit logging.

It is designed around the following workflow:

1. Users access the office network through an authentication mechanism.
2. Network activities are monitored by security monitoring components.
3. Security events are collected and processed.
4. Relevant security logs are recorded with cryptographic integrity verification.
5. Blockchain-based records provide a tamper-evident audit trail.
6. Administrators can review security events for monitoring and investigation.

##  System Architecture

```text
          OFFICE USER
               |
               v
       USER AUTHENTICATION
               |
               v
          FIREWALL
               |
               v
         OFFICE NETWORK
               |
               v
       SECURITY MONITOR
               |
               v
       EVENT COLLECTION
               |
               v
      CRYPTOGRAPHIC HASHING
               |
               v
       BLOCKCHAIN AUDIT LOG
               |
               v
       ADMIN DASHBOARD
               |
               v
     SECURITY INVESTIGATION
```

##  Key Features

### 1. Secure User Authentication
- User authentication before accessing protected resources.
- Password hashing using bcrypt.
- OTP-based authentication using PyOTP (proposed integration).

### 2. Network Monitoring
- Network discovery and scanning using Nmap.
- Identification of active network devices.
- Security assessment using appropriate authorized testing tools.

### 3. Security Event Logging
- Collection of relevant network security events.
- Logging of authentication and security-related activities.
- UDP Syslog integration (proposed integration).

### 4. Blockchain-Based Log Integrity
- Cryptographic hashing using SHA-256.
- Linking security records through blockchain-style structures.
- Detection of unauthorized changes to recorded logs.

### 5. Security Administration
- Centralized security monitoring concept.
- Review of recorded events.
- Support for security auditing and incident investigation.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web application framework |
| Blockchain | Tamper-evident audit logging |
| SHA-256 | Cryptographic hashing |
| bcrypt | Password hashing |
| PyOTP | OTP authentication |
| Nmap | Network discovery and scanning |
| Nikto | Web server security assessment |
| Burp Suite | Web application security testing |
| UDP Syslog | Security event collection |

*Note: These technologies represent the proposed project stack. Only list components as implemented after verifying them in the actual project.*

##  Security Considerations

- Use secure password storage instead of plaintext passwords.
- Validate user input.
- Protect authentication credentials and secret keys.
- Maintain integrity verification for security logs.
- Restrict monitoring and scanning to authorized networks.
- Avoid storing sensitive personal information directly on an immutable ledger.

##  Suggested Project Structure

```text
Blockchain-Based-Office-Network-Security/
│
├── app.py
├── blockchain.py
├── authentication.py
├── network_monitor.py
├── logger.py
│
├── templates/
│   ├── index.html
│   └── dashboard.html
│
├── static/
│   ├── css/
│   └── js/
│
├── logs/
│
├── requirements.txt
├── .gitignore
└── README.md
```

*This is a suggested structure, not a claim about the existing source-code files.*

##  Installation and Setup

### Prerequisites

- Python 3.10 or above
- Git
- Visual Studio Code or PyCharm
- Nmap (if network scanning is implemented)

### Step 1: Clone the repository

```bash
git clone https://github.com/Abinash1947/Blockchain-Based-Office-Network-Security.git
```

### Step 2: Navigate to the project

```bash
cd Blockchain-Based-Office-Network-Security
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the application

```bash
python app.py
```

If the Flask application is implemented, open:

```text
http://127.0.0.1:5000
```

##  Future Enhancements

- Real-time network threat detection.
- Advanced intrusion detection integration.
- Automated suspicious activity alerts.
- Role-based access control.
- Improved blockchain consensus and verification mechanisms.
- Interactive security analytics dashboard.
- Integration with SIEM platforms.
- Cloud-based security monitoring.

## Internship Information

**Organization:** NALCO Systems  
**Location:** Bhubaneswar, Odisha  
**Duration:** 15 May 2026 – 19 June 2026  
**Project:** Blockchain-Based Office Network Security and Logging System

The project provided an opportunity to explore cybersecurity concepts, network monitoring, secure authentication, cryptographic hashing, and blockchain-based audit logging.

##  Author

**Abinash Behera**

- GitHub: https://github.com/Abinash1947
- Domain: Computer Science and Engineering – Cybersecurity
- Interest Areas: Network Security, Ethical Hacking, Blockchain Security, and Application Security

---

If you find this project interesting, consider starring the repository.

**Disclaimer:** This project is intended for educational and authorized cybersecurity research purposes. Network scanning and security testing should only be performed on systems for which permission has been granted.

