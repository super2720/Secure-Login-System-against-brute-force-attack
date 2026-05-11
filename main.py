import time

def is_strong(password):
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in "!@#$%^&*" for c in password)
    return len(password) >= 8 and has_upper and has_digit and has_symbol

def log_attempt(username, status):
    with open("security_logs.txt", "a") as file:
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{timestamp}] User: {username} | Status: {status}\n")

print("--- Setup Your Security System ---")
user_db = input("Create Username: ")
while True:
    pass_db = input("Create Strong Password: ")
    if is_strong(pass_db):
        print("Account Secured!\n")
        break
        print("Weak! Use 8+ chars, Upper, Digit, and Symbol.")

attempts = 0
while attempts < 5:
    u = input("Username: ")
    p = input("Password: ")
    
    if u == user_db and p == pass_db:
        print("Access Granted!")
        log_attempt(u, "SUCCESS")
        break
    else:
        attempts += 1
        log_attempt(u, "FAILED")
        print(f"Wrong! Delaying system... ({5-attempts} left)")
        time.sleep(3)

if attempts == 5:
    print("CRITICAL: Account Locked!")
