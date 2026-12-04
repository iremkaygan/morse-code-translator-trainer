# Morse Code Translator and Trainer

**Course:** SE307 – Programming with Python  
**Topic Code:** SE307-48  
**Project Type:** Individual

## Student Information

- **Student Name:** İrem Ebrar Kayğan
- **Student Number:** 230201067
- **GitHub Username:** iremkaygan

## Project Description

This project is a Python-based Morse Code Translator and Trainer.

The program allows users to:

- Convert normal text into Morse code.
- Convert Morse code into normal text.
- Practise Morse code with a training mode and scoring system.
- Read text from a `.txt` file and translate it into Morse code.

## Technologies

- Python 3
- Visual Studio Code
- Git and GitHub
- Python standard libraries: `random` and `unittest`

## Installation and Usage

### Requirements

- Python 3 installed on your computer.
- Git installed on your computer.

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/iremkaygan/morse-code-translator-trainer.git
   ```

2. Open the project folder:

   ```bash
   cd morse-code-translator-trainer
   ```

3. Run the program:

   ```bash
   python main.py
   ```

### Program Menu

1. Text to Morse Code
2. Morse Code to Text
3. Training Mode
4. Translate Text File
5. Exit

For file translation, enter the name of a `.txt` file located in the project folder. The included `sample.txt` file can be used for testing.

## Testing

The project includes automated tests using Python's built-in `unittest` framework.

Run the tests with:

```bash
python -m unittest discover -s tests -v
```

The current test suite contains seven tests covering text translation, Morse translation, word spacing, empty input, unsupported characters and invalid Morse code.

## Data Sources

The project uses a built-in Morse code dictionary for English letters (A–Z) and numbers (0–9). No external dataset is required.

## Project Structure

```text
morse-code-translator-trainer/
│
├── main.py
├── morse.py
├── trainer.py
├── file_handler.py
├── sample.txt
├── requirements.txt
├── README.md
│
└── tests/
    └── test_morse.py
```

## Individual Contribution

This is an individual project. İrem Ebrar Kayğan completed the project design, Python implementation, testing, debugging, documentation and final preparation. ChatGPT was used as a support tool for programming guidance, code explanations and debugging.

## External Code, Libraries and AI Tools

- **External code:** No external source code was copied into the project.
- **External libraries:** No third-party Python packages are required. The project uses Python standard libraries.
- **AI tools:** ChatGPT was used for programming guidance, code explanations, debugging assistance and project documentation support. The code was implemented and tested by the student.

## Project Repository

[GitHub Repository – Morse Code Translator and Trainer](https://github.com/iremkaygan/morse-code-translator-trainer)