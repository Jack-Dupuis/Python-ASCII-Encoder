def ascii_encoder():
    
    print("------------------- ASCII Encoder Tool --------------------")
    print("Enter a phrase to get its ASCII codes. Type 'stop' to exit.")
    print("-----------------------------------------------------------")

    while True:
        phrase = input("Enter phrase: ")

        if phrase.lower() == "stop":
            break  # Exit the while loop

        code_list = [ord(char) for char in phrase]

        print("Codes:", code_list)
        print("-" * 20)

    print("Tool terminated. Goodbye!")

if __name__ == "__main__":
    ascii_encoder()