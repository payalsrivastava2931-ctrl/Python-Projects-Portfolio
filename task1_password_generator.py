import random
import string

def generate_password(length, use_digits=True, use_symbols=True):
    # Letters hamesha include rahenge (A-Z, a-z)
    characters = string.ascii_letters
    
    # User ki choice ke hisaab se numbers aur symbols add honge
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    # Random password banana
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("=== Password Generator ===")
    
    try:
        length = int(input("Password ki length kitni chahiye? (e.g., 12): "))
        if length < 4:
            print("Strong password ke liye kam se kam 4 characters rakhein.")
            return
            
        count = int(input("Kitne passwords generate karne hain? (e.g., 3): "))
        include_digits = input("Numbers include karne hain? (y/n): ").lower() == 'y'
        include_symbols = input("Symbols (@, #, $, etc.) include karne hain? (y/n): ").lower() == 'y'

        print("\nAapke Generated Passwords:")
        for i in range(1, count + 1):
            pwd = generate_password(length, include_digits, include_symbols)
            print(f"{i}. {pwd}")
            
    except ValueError:
        print("Error: Kripya sirf valid number enter karein.")

if __name__ == "__main__":
    main()
  
