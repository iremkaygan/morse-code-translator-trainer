from morse import text_to_morse, morse_to_text
from trainer import start_training
from file_handler import translate_file
def show_menu():
    print("\n===== MORSE CODE TRANSLATOR AND TRAINER =====")
    print("1. Text to Morse Code")
    print("2. Morse Code to Text")
    print("3. Training Mode")
    print("4. Translate Text File")
    print("5. Exit")


def main():
    while True:
        show_menu()

        choice = input("\nChoose an option (1-5): ")

        if choice == "1":
            text = input("Enter text: ")
            try:
                result = text_to_morse(text)
                print("Morse Code:", result)
            except ValueError as error:
                print("Error:", error)

        elif choice == "2":
            code = input("Enter Morse code (use / between words): ")
            try:
                result = morse_to_text(code)
                print("Translated Text:", result)
            except ValueError as error:
                print("Error:", error)

        elif choice == "3":
          start_training()

        elif choice == "4":
         filename = input("Enter the text file name: ")
         translate_file(filename)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()