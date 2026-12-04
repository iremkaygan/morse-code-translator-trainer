
# Morse Code Dictionary
# Maps English letters and numbers to Morse code.

MORSE_CODE = {
    "A": ".-",    "B": "-...",  "C": "-.-.",  "D": "-..",
    "E": ".",     "F": "..-.",  "G": "--.",   "H": "....",
    "I": "..",    "J": ".---",  "K": "-.-",   "L": ".-..",
    "M": "--",    "N": "-.",    "O": "---",   "P": ".--.",
    "Q": "--.-",  "R": ".-.",   "S": "...",   "T": "-",
    "U": "..-",   "V": "...-",  "W": ".--",   "X": "-..-",
    "Y": "-.--",  "Z": "--..",

    "0": "-----", "1": ".----", "2": "..---", "3": "...--",
    "4": "....-", "5": ".....", "6": "-....", "7": "--...",
    "8": "---..", "9": "----."
}

# Reverse dictionary for Morse-to-text translation
REVERSE_MORSE = {
    morse: character
    for character, morse in MORSE_CODE.items()
}

def text_to_morse(text):
    """Convert normal text into Morse code."""

    words = text.upper().split()
    morse_words = []

    for word in words:
        morse_letters = []

        for character in word:
            if character not in MORSE_CODE:
                raise ValueError(f"Unsupported character: {character}")

            morse_letters.append(MORSE_CODE[character])

        morse_words.append(" ".join(morse_letters))

    return " / ".join(morse_words)
def morse_to_text(code):
    """Convert Morse code into normal text."""

    if not code.strip():
        return ""

    words = code.strip().split("/")
    decoded_words = []

    for word in words:
        morse_letters = word.split()
        decoded_letters = []

        for morse_letter in morse_letters:
            if morse_letter not in REVERSE_MORSE:
                raise ValueError(f"Unknown Morse code: {morse_letter}")

            decoded_letters.append(REVERSE_MORSE[morse_letter])

        decoded_words.append("".join(decoded_letters))

    return " ".join(decoded_words)