🛡️ Secure Caesar Cipher Tool with Activity Logging
A robust Python-based encryption and decryption tool developed during my first task as a Cybersecurity Intern. This project goes beyond basic algorithms by implementing security best practices like password-protected access control and automated audit logging.
🚀 Features

Bi-directional Encryption: Support for both encryption and decryption using the Caesar Cipher algorithm.

Case-Sensitive Processing: Maintains the integrity of uppercase and lowercase letters while ignoring special characters.

Automated Audit Logs: Every operation is timestamped and saved to cipher_log.txt for tracking and accountability.

Security Access Control: Viewing history requires a secret key, using getpass to hide password input from the terminal. 
GitHub
GitHub
 +3

🛠️ Tech Stack
Language: Python 3.x
Standard Libraries: datetime (for logging), getpass (for secure input). 
SocialPrachar
SocialPrachar

⚙️ Installation & Usage
Clone the repository:
bash
git clone https://github.com
cd Secure-Cipher-Tool


Run the application:
bash
python main.py


Operations:
Choose (E) to encrypt a message.
Choose (D) to decrypt a message.
Choose (V) to view the history (Requires password: intern2024). 

🧠 Key Learnings
During this project, I deepened my understanding of:

Modular Programming: Designing functions that handle specific security tasks.

File Security: Managing persistent data storage while protecting sensitive history.

The Defender's Mindset: Implementing features that prevent "shoulder surfing" and unauthorized data access.
Modular Programming: Designing functions that handle specific security tasks.
File Security: Managing persistent data storage while protecting sensitive history.
The Defender's Mindset: Implementing features that prevent "shoulder surfing" and unauthorized data access. 
