# Program to check if a character is an alphabet

def is_alphabet(char):
    if char.isalpha():
        return True
    else:
        return False

# Example usage
char = input("Enter a character: ")

if len(char) == 1:
    if is_alphabet(char):
        print(f"'{char}' is an alphabet.")
    else:
        print(f"'{char}' is not an alphabet.")
else:
    print("Please enter a single character.")