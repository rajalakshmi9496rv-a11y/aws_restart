def shift_character(char, key):

  if char.isalpha():
     base= ord('A') if char.isupper() else ord('a')

     return chr((ord(char) - base + key) % 25 + base)
  else:
     return char
  
def encrypt_message(message, key):
    encrypted = ""
    for char in message:
        encrypted += shift_character(char, key)
    return encrypted
    
def main():
    message = input("Enter a meesage to encrypt:")
    key = int(input("Enter shift key (1-25): "))
    encrypted = encrypt_message(message, key)
    print("Encrypted Message:", encrypted)
    
if __name__== "__main__":
    main()
   
   
 


