import datetime

def caesar_cipher(text, shift, mode="encrypt"):
    """
    Encrypts or decrypts text using a Caesar cipher.
    """
    result = ""
    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isupper():
            result += chr((ord(char) + shift - 65) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) + shift - 97) % 26 + 97)
        else:
            result += char
    return result

def log_to_file(mode, original, result, shift):
    """
    Appends the operation details to a log file.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = (
        f"[{timestamp}] MODE: {mode.upper()} | SHIFT: {shift}\n"
        f"INPUT:  {original}\n"
        f"OUTPUT: {result}\n"
        + "-" * 40 + "\n"
    )
    
    with open("cipher_log.txt", "a", encoding="utf-8") as f:
        f.write(log_entry)

def main():
    print("--- Intern Project: Caesar Cipher Tool with Auto-Logging ---")
    
    while True:
        choice = input("\n(E)ncrypt, (D)ecrypt, or (Q)uit? ").strip().upper()
        
        if choice == "Q":
            print("Exiting. Check 'cipher_log.txt' for your history!")
            break
            
        if choice in ["E", "D"]:
            message = input("Enter message: ")
            try:
                shift_val = int(input("Enter shift: "))
            except ValueError:
                print("Error: Shift must be an integer.")
                continue
                
            mode = "encrypt" if choice == "E" else "decrypt"
            output = caesar_cipher(message, shift_val, mode)
            
            log_to_file(mode, message, output, shift_val)
            
            print(f"\nResult: {output}")
            print("(Saved to cipher_log.txt)")
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()

