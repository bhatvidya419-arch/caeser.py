def caesar_cipher(text, shift, mode='encrypt'):
    """
    Performs Caesar Cipher encryption or decryption.
    :param text: The string to be processed
    :param shift: The integer value for character rotation
    :param mode: 'encrypt' or 'decrypt'
    :return: The processed string
    """
    result = ""
    
    # If decrypting, we simply reverse the shift
    if mode == 'decrypt':
        shift = -shift

    for char in text:
        # Process uppercase letters
        if char.isupper():
            # Apply shift and wrap around using modulo 26
            result += chr((ord(char) + shift - 65) % 26 + 65)
        # Process lowercase letters
        elif char.islower():
            result += chr((ord(char) + shift - 97) % 26 + 97)
        # Leave non-alphabetic characters as they are
        else:
            result += char
            
    return result

def main():
    print("--- Intern Project: Caesar Cipher Tool ---")
    
    while True:
        choice = input("\nDo you want to (E)ncrypt, (D)ecrypt, or (Q)uit? ").upper()
        
        if choice == 'Q':
            print("Exiting tool. Have a great day!")
            break
            
        if choice in ['E', 'D']:
            message = input("Enter your message: ")
            try:
                shift_val = int(input("Enter shift value (e.g., 3): "))
            except ValueError:
                print("Invalid input. Please enter a number for the shift.")
                continue
                
            mode = 'encrypt' if choice == 'E' else 'decrypt'
            output = caesar_cipher(message, shift_val, mode)
            
            print(f"\nResulting Text: {output}")
        else:
            print("Invalid choice, please select E, D, or Q.")

if __name__ == "__main__":
    main()

import datetime

def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    if mode == 'decrypt':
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
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_entry = (
        f"[{timestamp}] MODE: {mode.upper()} | SHIFT: {shift}\n"
        f"INPUT:  {original}\n"
        f"OUTPUT: {result}\n"
        + "-"*40 + "\n"
    )
    
    # Using 'a' mode to append data to the end of the file
    # We specify utf-8 encoding to ensure all characters are handled correctly
    with open("cipher_log.txt", "a", encoding="utf-8") as f:
        f.write(log_entry)

def main():
    print("--- Intern Project: Caesar Cipher Tool with Auto-Logging ---")
    
    while True:
        choice = input("\n(E)ncrypt, (D)ecrypt, or (Q)uit? ").upper()
        
        if choice == 'Q':
            print("Exiting. Check 'cipher_log.txt' for your history!")
            break
            
        if choice in ['E', 'D']:
            message = input("Enter message: ")
            try:
                shift_val = int(input("Enter shift: "))
            except ValueError:
                print("Error: Shift must be an integer.")
                continue
                
            mode = 'encrypt' if choice == 'E' else 'decrypt'
            output = caesar_cipher(message, shift_val, mode)
            
            # Auto-save the results
            log_to_file(mode, message, output, shift_val)
            
            print(f"\nResult: {output}")
            print("(Saved to cipher_log.txt)")
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()

