# Roman Numerals Converter

A Python command-line program that converts between **Roman numerals** and **integers**, while validating Roman numeral rules.

---

## Features

* Convert **Roman numerals → integers**
* Convert **integers → Roman numerals**
* Detect **invalid Roman numeral inputs**
* Interactive **CLI menu**
* Supports numbers from **1 to 3999**
* Clear and readable Python implementation

---

## Roman Numeral Symbols

| Symbol | Value |
| ------ | ----- |
| I      | 1     |
| V      | 5     |
| X      | 10    |
| L      | 50    |
| C      | 100   |
| D      | 500   |
| M      | 1000  |

---

## Validation Rules

The program checks Roman numerals using these rules:

* Only valid symbols are allowed: `I V X L C D M`
* `V`, `L`, and `D` **cannot repeat**
* `I`, `X`, `C`, and `M` can repeat **up to three times**
* Valid subtraction pairs are:

  * `I` before `V` or `X`
  * `X` before `L` or `C`
  * `C` before `D` or `M`

---

## Examples of Invalid Roman Numerals

```
VV
IL
VX
IIII
```

---

## Example Program Usage

### Convert Roman numeral to number

```
Enter a Roman numeral: XIV
XIV → 14
```

### Convert number to Roman numeral

```
Enter a number: 19
19 → XIX
```

---

## Installation

Make sure Python is installed on your system.

Clone the repository:

```
git clone https://github.com/Azease-SA/roman-numerals-converter.git
```

Move into the project folder:

```
cd roman-numerals-converter
```

Run the program:

```
python roman_converter.py
```

---

## Project Structure

```
roman-numerals-converter
│
├── roman-numerals-converter.py
└── README.md
```

---

## Author

Developed by **Azease** as a Python learning project.

---

## License

This project is free to use and modify.
