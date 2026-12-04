from morse import text_to_morse


def translate_file(filename):
    """Read a text file and translate its content into Morse code."""

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        if not text.strip():
            print("The file is empty.")
            return

        morse_result = text_to_morse(text)

        print("\n===== FILE TRANSLATION RESULT =====")
        print("Original text:", text)
        print("Morse code:", morse_result)

    except FileNotFoundError:
        print("Error: File not found.")

    except ValueError as error:
        print("Error:", error)