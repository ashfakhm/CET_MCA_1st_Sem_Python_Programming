# CET MCA Semester 1 Python Programming

Practical lab exercises and problem-solving implementations for the first-semester Master of Computer Applications (MCA) curriculum at the College of Engineering Trivandrum (CET).

<p align="center">
  <img src="https://shieldcn.dev/badge/Python-3.14-3776AB.svg?variant=secondary&logo=python" alt="Python 3.14" />
  <img src="https://shieldcn.dev/badge/Curriculum-CET_MCA_Sem_1-7c3aed.svg?variant=secondary" alt="Curriculum: CET MCA Sem 1" />
  <img src="https://shieldcn.dev/badge/Status-Active_Lab-059669.svg?variant=secondary" alt="Status: Active Lab" />
</p>

---

```mermaid
flowchart LR
    subgraph Lab01["Input & Validation"]
        direction TB
        A["1.py: Email Parser"]
        A --> A1["Extract Username & Domain"]
        A --> A2["Validate Domain Extension"]
    end

    subgraph Lab02["Data Collections"]
        direction TB
        B["2.py: Shopping Cart"]
        B --> B1["Remove Minimum Value"]
        B --> B2["Apply 10% Discount via Comprehension"]
        B --> B3["Format Currency Total"]
    end

    subgraph Lab03["Text Processing"]
        direction TB
        C["3.py: String Manipulation"]
        C --> C1["Case Conversion & Slicing"]
        C --> C2["Substring Search & Replacement"]
        C --> C3["Index Stride Filtering"]
    end

    subgraph Lab04["List Operations"]
        direction TB
        D["4.py: List Practice"]
        D --> D1["Sort, Reverse & Insert"]
        D --> D2["Append, Remove & Pop"]
        D --> D3["Digit Extract & Binary Convert"]
    end

    subgraph Lab05["Dictionary & Matrix Operations"]
        direction TB
        E["5.py: Dictionary & Matrix Practice"]
        E --> E1["Create, Insert & Lookup"]
        E --> E2["Merge & Update"]
        E --> E3["Swap & Sort Keys"]
        E --> E4["1D & 2D Matrices (Pure Python)"]
        E --> E5["3D Transpose (No NumPy)"]
    end

    subgraph Lab06["Score Processing"]
        direction TB
        F["6.py: Tournament Points"]
        F --> F1["Parse Scores & Compare"]
        F --> F2["Count W/D/L & Calculate Points"]
        F --> F3["Build Summary Dictionary"]
    end

    subgraph Lab07["Pattern Generation"]
        direction TB
        G["7.py: Star Pattern"]
        G --> G1["Increasing Stars Loop"]
        G --> G2["Decreasing Stars Loop"]
    end

    subgraph Lab08["Math Functions"]
        direction TB
        H["8.py: GCD Calculator"]
        H --> H1["Euclidean Algorithm"]
        H --> H2["Modulo Iteration"]
    end

    subgraph Lab09["Frequency Analysis"]
        direction TB
        I["9.py: Character Frequency"]
        I --> I1["Dictionary Counting"]
        I --> I2["Iterate & Tally"]
    end

    subgraph Lab10["Series Generation"]
        direction TB
        J["10.py: Fibonacci Series"]
        J --> J1["Iterative Generation"]
        J --> J2["Tuple Unpacking Swap"]
    end

    subgraph Lab11["String Expression"]
        direction TB
        K["11.py: n+nn+nnn"]
        K --> K1["String Repetition"]
        K --> K2["Type Conversion & Sum"]
    end

    subgraph Lab12["Text Analysis"]
        direction TB
        L["12.py: Longest Word"]
        L --> L1["Split & Iterate"]
        L --> L2["Max by Key Length"]
    end

    subgraph Lab13["Functional Programming"]
        direction TB
        M["13.py: Area Calculator"]
        M --> M1["Lambda: Square"]
        M --> M2["Lambda: Rectangle"]
        M --> M3["Lambda: Triangle"]
    end

    Lab01 --> Lab02 --> Lab03 --> Lab04 --> Lab05 --> Lab06 --> Lab07 --> Lab08 --> Lab09 --> Lab10 --> Lab11 --> Lab12 --> Lab13
```

---

## Overview

This repository contains Python programming laboratory implementations developed for the first-semester MCA coursework at the College of Engineering Trivandrum (CET). Each program demonstrates fundamental concepts in Python 3.14, spanning user input handling, string parsing, list transformations, dictionary operations, pure-Python matrix workflows (1D/2D addition and 3D transpose without NumPy), score parsing, tournament points aggregation, pattern generation, GCD computation via Euclidean algorithm, character frequency analysis, Fibonacci series generation, string-based numeric expressions, longest word detection, and lambda-based functional area calculations.

Programs are organised into two folders:

- `01_Actual_Lab_Problems/` — record-bound lab programs written for submission.
- `02_Playground/` — theory-class practice and concept exploration (not for records). Current `1.py`–`13.py` exercises live here.

---

## Program Index

| Script         | Topic                             | Key Concepts                                                                                                     | Status   |
| -------------- | --------------------------------- | ---------------------------------------------------------------------------------------------------------------- | -------- |
| [1.py](./02_Playground/1.py) | Email Address Parser & Validator  | String splitting (`split`), title formatting (`title`), suffix checking (`endswith`)                             | Complete |
| [2.py](./02_Playground/2.py) | Shopping Cart Discount Calculator | List manipulation (`min`, `remove`), list comprehension, aggregation (`sum`), decimal formatting                 | Complete |
| [3.py](./02_Playground/3.py) | String Methods & Slicing Suite    | Case transformation, substring slicing, midpoint division, string strip, character replacement, stride filtering | Complete |
| [4.py](./02_Playground/4.py) | List Operations Practice          | Sorting (`sort`), reversing (`reverse`), insertion (`insert`/`append`), removal (`remove`/`pop`/`clear`), digit extraction, binary conversion (`bin`), square roots (`math.sqrt`), manual number reversal | Complete |
| [5.py](./02_Playground/5.py) | Dictionary & Matrix Operations Practice | Dict creation, insertion, lookup, deletion (`pop`/`clear`), values/keys extraction, update, merge (`\|`), variable swapping, sorting (`sorted`), 1D list matrix, 2D addition via list comprehensions, 3D transpose by axis reversal (no NumPy) | Complete |
| [6.py](./02_Playground/6.py) | Sports Tournament Points Table Generator | Score parsing (`split`/`map`), conditional counting, points accumulation (3/1/0), dictionary summary | Complete |
| [7.py](./02_Playground/7.py) | Star Pattern Generator | Nested loops, string repetition (`*`), increasing/decreasing pattern, function abstraction | Complete |
| [8.py](./02_Playground/8.py) | GCD Calculator | Euclidean algorithm, modulo operation (`%`), tuple unpacking, `while` loop | Complete |
| [9.py](./02_Playground/9.py) | Character Frequency Counter | Dictionary tally, string iteration, membership testing (`in`), key-value accumulation | Complete |
| [10.py](./02_Playground/10.py) | Fibonacci Series Generator | Iterative sequence generation, tuple unpacking swap, list accumulation (`append`) | Complete |
| [11.py](./02_Playground/11.py) | n + nn + nnn Expression Evaluator | String repetition, type conversion (`str`/`int`), arithmetic composition | Complete |
| [12.py](./02_Playground/12.py) | Longest Word Length Finder | String splitting (`split`), `max` with `key=len`, length calculation (`len`) | Complete |
| [13.py](./02_Playground/13.py) | Lambda Area Calculator | Lambda functions, square/rectangle/triangle area formulas, formatted output (`:.2f`) | Complete |

---

## Actual Lab Programs Index (`01_Actual_Lab_Problems/`)

| Script | Topic | Key Concepts | Status |
| ------ | ----- | ------------ | ------ |
| [01.py](./01_Actual_Lab_Problems/01.py) | Circle Area & Perimeter | Arithmetic expressions, exponent (`**`), formatted output (`:.2f`) | Complete |
| [02.py](./01_Actual_Lab_Problems/02.py) | Swap Two Numbers | Tuple packing/unpacking (`b,a = a,b`) | Complete |
| [03.py](./01_Actual_Lab_Problems/03.py) | Largest of Three | Conditional branching (`if`/`elif`/`else`), comparison chaining | Complete |
| [04.py](./01_Actual_Lab_Problems/04.py) | Basic Arithmetic Operators | `match` statement, operator dispatch, zero-division guard | Complete |
| [05.py](./01_Actual_Lab_Problems/05.py) | Multiplication Table | `for` loop with `range`, f-string formatting | Complete |
| [06.py](./01_Actual_Lab_Problems/06.py) | Sum of First 100 Even Numbers | `while` loop, counter guard, modulo (`%`) | Complete |
| [07.py](./01_Actual_Lab_Problems/07.py) | Factorial | Iterative accumulation, `for` loop with `range` | Complete |
| [08.py](./01_Actual_Lab_Problems/08.py) | Count Digits | `while` loop, floor division (`//`) | Complete |
| [09.py](./01_Actual_Lab_Problems/09.py) | Leap Year Checker | Gregorian 400/100/4 rules, conditional branching | Complete |
| [10.py](./01_Actual_Lab_Problems/10.py) | Quadratic Roots Solver | Discriminant, `math.sqrt`, `a=0` and negative-discriminant guards | Complete |
| [11.py](./01_Actual_Lab_Problems/11.py) | First & Last Character Swap | String slicing (`[0]`, `[-1]`, `[1:-1]`), concatenation, length guard (`len(s) >= 2`) | Complete |
| [12.py](./01_Actual_Lab_Problems/12.py) | First & Last Colours | Comma separation (`split(',')`), list comprehension, whitespace strip (`strip()`) | Complete |
| [13.py](./01_Actual_Lab_Problems/13.py) | Character Swap at Same Position | String pairing (`zip`), character alternation accumulation | Complete |
| [14.py](./01_Actual_Lab_Problems/14.py) | Sort Dictionary by Keys | `sorted()` with `lambda`, dictionary reconstruction (`dict()`), ascending and descending (`reverse=True`) | Complete |
| [15.py](./01_Actual_Lab_Problems/15.py) | Merge Two Dictionaries | Dictionary copying (`copy()`), in-place update (`update()`) | Complete |
| [16.py](./01_Actual_Lab_Problems/16.py) | Greatest Common Divisor | Euclidean algorithm, modulo operation (`%`), remainder variable, `while` loop | Complete |
| [17.py](./01_Actual_Lab_Problems/17.py) | Remove Even Numbers from a List | List comprehension, modulo operation (`%`), list filtering | Complete |
| [18.py](./01_Actual_Lab_Problems/18.py) | Factorial Using a Function | Function definition, iterative accumulation | Complete |
| [19.py](./01_Actual_Lab_Problems/19.py) | Fibonacci Series | Iterative sequence generation, tuple assignment | Complete |
| [20.py](./01_Actual_Lab_Problems/20.py) | Character Frequency | Dictionary counting, `dict.get()` | Complete |
| [21.py](./01_Actual_Lab_Problems/21.py) | Add String Suffix | `str.endswith()`, conditional concatenation | Complete |
| [22.py](./01_Actual_Lab_Problems/22.py) | Nested-Loop Star Pattern | Nested `for` loops, ascending and descending rows | Complete |
| [23.py](./01_Actual_Lab_Problems/23.py) | Graphics Package | Packages, built-in `math` module, selective and wildcard imports | Complete |
| [24.py](./01_Actual_Lab_Problems/24.py) | Bank Account | Constructor, deposit and withdrawal methods | Complete |
| [25.py](./01_Actual_Lab_Problems/25.py) | Time Addition | Private attributes, `__add__` operator overloading | Complete |
| [26.py](./01_Actual_Lab_Problems/26.py) | Publisher, Book, Python | Inheritance, base constructors, method overriding | Complete |
| [27.py](./01_Actual_Lab_Problems/27.py) | Copy Odd Lines Between Files | Context managers (`with open`), `enumerate()`, modulo line filtering | Complete |
| [28.py](./01_Actual_Lab_Problems/28.py) | Read CSV Rows as Lists | `csv.reader`, file I/O with `newline=""`, row iteration | Complete |
| [29.py](./01_Actual_Lab_Problems/29.py) | Read Specific CSV Columns | `csv.DictReader`, `fieldnames`, column selection via list comprehension | Complete |
| [30.py](./01_Actual_Lab_Problems/30.py) | Write & Read Dictionary CSV | `csv.DictWriter`, `writeheader()`, `writerow()`, `csv.DictReader` | Complete |

---

## Core Capabilities

- **Input Parsing & Validation:** Extract components such as usernames, domains, and top-level extensions from formatted user strings with boundary validation.
- **Collection Transformation:** Manipulate numeric lists by identifying minimum entries, generating discounted price collections with list comprehensions, and computing rounded totals.
- **String Manipulation:** Apply standard library string methods and slicing syntax to reverse, subdivide, search, count, and filter character sequences.
- **List Operations:** Demonstrate 14 essential list workflows — sorting, reversing, indexed insertion/removal, digit extraction, binary conversion, and manual number reversal with input validation.
- **Dictionary & Matrix Operations:** Demonstrate 16 workflows — key-value creation, lookup, deletion, merging via `|`, view extraction (`keys`/`values`), in-place update, key-sorted ordering, plus pure-Python 1D/2D/3D matrix creation, 2D addition, and 3D transpose without NumPy.
- **Score Processing & Aggregation:** Parse hyphen-delimited score strings, classify wins/draws/losses, accumulate league points (3 for win / 1 for draw), and emit a summary dictionary.
- **Pattern Generation:** Build increasing/decreasing star patterns using nested loops and string repetition with function abstraction.
- **Mathematical Computation:** Calculate GCD via iterative Euclidean algorithm with modulo and explicit remainder updates.
- **Frequency Analysis:** Count character occurrences using dictionary tallying and membership testing.
- **Series Generation:** Generate Fibonacci sequences iteratively with tuple swap and list accumulation.
- **Expression Evaluation:** Compute `n + nn + nnn` via string repetition and type conversion.
- **Text Analysis:** Find longest word length using `max` with `key=len` after splitting input strings.
- **Functional Programming:** Calculate geometric areas (square, rectangle, triangle) using concise lambda functions and formatted output.

---

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/ashfakhm/CET_MCA_1st_Sem_Python_Programming.git
cd CET_MCA_1st_Sem_Python_Programming
```

### 2. Verify Python Installation

Ensure Python 3.14 or higher is installed (see `.python-version`):

```bash
python3 --version
```

All lab programs run on the standard Python runtime with no required third-party dependencies. Pure-Python matrix operations in `02_Playground/5.py` avoid NumPy. If `uv` is available, an optional environment can be set up via:

```bash
uv sync
```

---

## Program Usage & Outputs

### Program 1: Email Address Parser (`02_Playground/1.py`)

Takes an email address as input, separates the username and domain, and verifies whether the domain ends with `.com`.

```bash
python3 02_Playground/1.py
```

**Example Run:**

```text
Enter Your Email Address alex.morgan@gmail.com
Username : Alex.Morgan
Domain : gmail
Extension : com
Ends With .com? :True
```

---

### Program 2: Shopping Cart Price Calculator (`02_Playground/2.py`)

Removes the lowest-priced item from a price list, applies a 10% discount to all remaining items using list comprehensions, and outputs the final formatted total.

```bash
python3 02_Playground/2.py
```

**Example Run:**

```text
Final total: $159.75
```

---

### Program 3: String Methods Practice (`02_Playground/3.py`)

Executes a comprehensive sequence of string operations including case conversions, length calculation, substring extraction, string division, character replacement, and index searching.

```bash
python3 02_Playground/3.py
```

**Example Run:**

```text
Enter a string: Data Science
Capital: DATA SCIENCE
Lowercase: data science
Camel case: dataScience
Enter another string: Analytics
Concatenated string: Data Science Analytics
Number of characters: 12
4th character: a
Substring: ata
First part: Data S
Second part: cience
Without leading/trailing whitespace: Data Science
After replacing "a" with "f": Dftf Science
After removing even-indexed characters: aaSine
Number of occurrences of "a": 2
Index of "o": -1 (not found)
```

---

### Program 4: List Operations Practice (`02_Playground/4.py`)

Demonstrates 14 common list operations — sorting, reversing, element insertion/removal by value and position, clearing, length counting, digit extraction, binary conversion, square-root mapping, copying, and manual number reversal without built-ins.

```bash
python3 02_Playground/4.py
```

**Example Run (abridged):**

```text
Enter numbers separated by spaces: 10 30 20
Original list: [10, 30, 20]
Sorted list: [10, 20, 30]
Reversed list: [30, 20, 10]
Enter an element to add: 50
List after adding 50: [30, 20, 10, 50]
Enter an element to remove: 20
List after removing 20: [30, 10, 50]
Enter the position to remove: 1
Removed element: 10
List after removing position 1: [30, 50]
List after removing all elements: []
Number of elements: 5
Enter a number: 12345
Digits: [1, 2, 3, 4, 5]
Enter a number: 10
Binary representation: 0b1010
Numbers: [4, 9, 16, 25, 36]
Square roots: [2.0, 3.0, 4.0, 5.0, 6.0]
Original list: [10, 20, 30, 40]
Copied list: [10, 20, 30, 40]
Enter a number: 12345
Original number: 12345
Reversed number: 54321
Enter an element to insert: 99
Enter the position: 1
List after inserting 99 at position 1: [10, 99, 20, 30, 40]
```

---

### Program 5: Dictionary & Matrix Operations Practice (`02_Playground/5.py`)

Demonstrates 16 operations — dictionary creation from user input, key-value insertion, lookup, value deletion vs key removal, clearing, `values()`/`keys()` extraction, in-place update, merging with `|`, variable swapping, key-sorted ordering, plus pure-Python 1D matrix, 2D matrix addition, and 3D transpose without NumPy.

```bash
python3 02_Playground/5.py
```

**Example Run (abridged):**

```text
Enter your name: Ash
Enter your age: 20
Dictionary: {'name': 'Ash', 'age': 20}
Enter a key: course
Enter a value: MCA
Dictionary after insertion: {'name': 'Ash', 'age': 20, 'course': 'MCA'}
Enter a key to search: name
Value: Ash
Enter the key whose value you want to delete: course
Dictionary after deleting the value: {'name': 'Ash', 'age': 20, 'course': None}
Enter the key to remove: course
Removed value: None
Dictionary after removing the key: {'name': 'Ash', 'age': 20}
Dictionary after removing all values: {}
All values: ['Ash', 20, 'Computer Science']
Dictionary after updating age: {'name': 'Ash', 'age': 21, 'course': 'Computer Science'}
All keys: ['name', 'age', 'course']
Merged dictionary: {'name': 'Ash', 'age': 20, 'course': 'Computer Science', 'college': 'ABC College'}
First number: 20
Second number: 10
First number: 20
Second number: 10
Original dictionary: {'John': 75, 'Alex': 90, 'David': 60, 'Sam': 85}
Sorted dictionary: {'Alex': 90, 'David': 60, 'John': 75, 'Sam': 85}
1D matrix: [10, 20, 30, 40, 50]
First matrix: [[1, 2], [3, 4]]
Second matrix: [[5, 6], [7, 8]]
Result after addition: [[6, 8], [10, 12]]
[6, 8]
[10, 12]
Original 3D matrix: [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
Transposed 3D matrix: [[[1, 5], [3, 7]], [[2, 6], [4, 8]]]
```

---

### Program 6: Sports Tournament Points Table Generator (`02_Playground/6.py`)

Processes a list of hyphen-delimited match scores, compares team vs opponent scores, counts wins/draws/losses, calculates total league points (3 per win, 1 per draw), and stores results in a summary dictionary.

```bash
python3 02_Playground/6.py
```

**Example Run:**

```text
Match results: ['3-1', '0-0', '1-2', '2-2', '4-0']
Summary: {'Wins': 2, 'Draws': 2, 'Losses': 1, 'Total Points': 8}
```

---

### Program 7: Star Pattern Generator (`02_Playground/7.py`)

Prints an increasing then decreasing star pattern based on user input, using a function with loop-driven string repetition.

```bash
python3 02_Playground/7.py
```

**Example Run:**

```text
Enter a number: 3
*
**
***
**
*
```

---

### Program 8: GCD Calculator (`02_Playground/8.py`)

Computes the greatest common divisor of two integers using the iterative Euclidean algorithm with modulo and tuple unpacking.

```bash
python3 02_Playground/8.py
```

**Example Run:**

```text
Enter the first number: 48
Enter the second number: 18
GCD of 48 and 18: 6
```

---

### Program 9: Character Frequency Counter (`02_Playground/9.py`)

Counts the frequency of each character in a user-provided string using dictionary tallying.

```bash
python3 02_Playground/9.py
```

**Example Run:**

```text
Enter a string: hello
Character frequency: {'h': 1, 'e': 1, 'l': 2, 'o': 1}
```

---

### Program 10: Fibonacci Series Generator (`02_Playground/10.py`)

Generates a Fibonacci series with the specified number of terms using iterative tuple unpacking.

```bash
python3 02_Playground/10.py
```

**Example Run:**

```text
Enter the number of terms: 7
Fibonacci series: [0, 1, 1, 2, 3, 5, 8]
```

---

### Program 11: n + nn + nnn Expression Evaluator (`02_Playground/11.py`)

Accepts an integer `n` and computes `n + nn + nnn` via string repetition and type conversion.

```bash
python3 02_Playground/11.py
```

**Example Run:**

```text
Enter a number: 5
Result of n + nn + nnn: 615
```

---

### Program 12: Longest Word Length Finder (`02_Playground/12.py`)

Accepts a list of words and returns the length of the longest word using `max` with `key=len`.

```bash
python3 02_Playground/12.py
```

**Example Run:**

```text
Enter words separated by spaces: hi hello world
Length of the longest word: 5
```

---

### Program 13: Lambda Area Calculator (`02_Playground/13.py`)

Calculates areas of a square, rectangle, and triangle using lambda functions and formatted output.

```bash
python3 02_Playground/13.py
```

**Example Run:**

```text
Enter the side of the square: 4
Enter the length of the rectangle: 5
Enter the width of the rectangle: 3
Enter the base of the triangle: 6
Enter the height of the triangle: 4
Area of square: 16.00
Area of rectangle: 15.00
Area of triangle: 12.00
```

---

## Actual Lab Programs Usage & Outputs

### Lab 01: Circle Area & Perimeter (`01_Actual_Lab_Problems/01.py`)

Reads the circle radius and prints area and perimeter with `pi=3.14`.

```bash
python3 01_Actual_Lab_Problems/01.py
```

**Example Run:**

```text
Enter Radius Of Circle You Want To Find Area And Perimeter: 5
Area And Perimeter Of Circle With radius 5 is
Area = 78.50
Perimeter is 31.40
```

---

### Lab 02: Swap Two Numbers (`01_Actual_Lab_Problems/02.py`)

Reads two integers and swaps them via tuple packing/unpacking.

```bash
python3 01_Actual_Lab_Problems/02.py
```

**Example Run:**

```text
Enter Two Number You Want To Swap:
10
20
Currently
 A has 10 and
 B has 20
After Swapping
 A Now Has 20
 B Now Has 10
```

---

### Lab 03: Largest of Three (`01_Actual_Lab_Problems/03.py`)

Reads three integers and prints the largest, reporting equality when all three match.

```bash
python3 01_Actual_Lab_Problems/03.py
```

**Example Run:**

```text
Enter Three Numbers You Want To Find The Largest Of Three
5
9
3
You Typed 5, 9, 3
9 is Largest
```

---

### Lab 04: Basic Arithmetic Operators (`01_Actual_Lab_Problems/04.py`)

Reads two integers plus an operator and evaluates `+`, `-`, `*`, `/` via `match`, with a zero-division guard.

```bash
python3 01_Actual_Lab_Problems/04.py
```

**Example Run:**

```text
Enter Two Numbers You Want to Do Basic Arithmetic Operations
Enter first number: 8
Enter second number: 2
Enter operation (+, -, *, /): *
16
```

---

### Lab 05: Multiplication Table (`01_Actual_Lab_Problems/05.py`)

Reads a number and a count `n`, then prints the `number x i` table for `i` in `1..n`.

```bash
python3 01_Actual_Lab_Problems/05.py
```

**Example Run:**

```text
Enter a number: 5
How many multiples? 3
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
```

---

### Lab 06: Sum of First 100 Even Numbers (`01_Actual_Lab_Problems/06.py`)

Accumulates the first 100 even numbers with a `while` loop and counter guard (no input needed).

```bash
python3 01_Actual_Lab_Problems/06.py
```

**Example Run:**

```text
Sum Of First 100 Even Numbers Are 10100
```

---

### Lab 07: Factorial (`01_Actual_Lab_Problems/07.py`)

Reads `n` and computes the factorial by iterative accumulation.

```bash
python3 01_Actual_Lab_Problems/07.py
```

**Example Run:**

```text
Enter The Number You Want To Find Factorial of: 5
Factorial of 5 is 120
```

---

### Lab 08: Count Digits (`01_Actual_Lab_Problems/08.py`)

Reads a positive integer and counts its digits by repeated floor division.

```bash
python3 01_Actual_Lab_Problems/08.py
```

**Example Run:**

```text
Enter The Number You Want To Find The Count Of Digits: 12345
The Number Of Digits in 12345 is 5
```

---

### Lab 09: Leap Year Checker (`01_Actual_Lab_Problems/09.py`)

Reads a year and applies the Gregorian 400/100/4 rules.

```bash
python3 01_Actual_Lab_Problems/09.py
```

**Example Run:**

```text
Enter a year: 2000
Leap year
```

---

### Lab 10: Quadratic Roots Solver (`01_Actual_Lab_Problems/10.py`)

Reads `a`, `b`, `c` and solves real roots via the discriminant, guarding `a=0` and negative discriminants.

```bash
python3 01_Actual_Lab_Problems/10.py
```

**Example Run:**

```text
Enter a: 1
Enter b: -3
Enter c: 2
Root 1: 2.0
Root 2: 1.0
```

---

### Lab 11: First & Last Character Swap (`01_Actual_Lab_Problems/11.py`)

Swaps the first and last characters of a user-supplied string using slicing and concatenation, requiring at least 2 characters.

```bash
python3 01_Actual_Lab_Problems/11.py
```

**Example Run:**

```text
Enter a string: python
New string: nythop
```

---

### Lab 12: First & Last Colours (`01_Actual_Lab_Problems/12.py`)

Parses a comma-separated list of colors, trims whitespace with list comprehension, and prints the first and last entries.

```bash
python3 01_Actual_Lab_Problems/12.py
```

**Example Run:**

```text
Enter colours separated by commas: red, green, blue, yellow
First colour: red
Last colour: yellow
```

---

### Lab 13: Character Swap at Same Position (`01_Actual_Lab_Problems/13.py`)

Pairs characters from two input strings using `zip()` and alternates their order (`b + a`) into a single resulting string.

```bash
python3 01_Actual_Lab_Problems/13.py
```

**Example Run:**

```text
Enter first string: abc
Enter second string: xyz
Result: xaybzc
```

---

### Lab 14: Sort Dictionary by Keys (`01_Actual_Lab_Problems/14.py`)

Sorts a student dictionary by keys in ascending and descending order using `sorted()` with a lambda key extractor.

```bash
python3 01_Actual_Lab_Problems/14.py
```

**Example Run:**

```text
Ascending order: {'Age': 22, 'Gender': 'M', 'Name': 'Ashfakh', 'Phone': None}
Descending order: {'Phone': None, 'Name': 'Ashfakh', 'Gender': 'M', 'Age': 22}
```

---

### Lab 15: Merge Two Dictionaries (`01_Actual_Lab_Problems/15.py`)

Merges two dictionaries by making a shallow copy of the first and updating it in-place with the second dictionary.

```bash
python3 01_Actual_Lab_Problems/15.py
```

**Example Run:**

```text
Merged dictionary: {'a': 1, 'b': 2, 'c': 3, 'd': 4}
```

---

### Lab 16: Greatest Common Divisor (`01_Actual_Lab_Problems/16.py`)

Calculates the greatest common divisor of two integers using the iterative Euclidean algorithm.

```bash
python3 01_Actual_Lab_Problems/16.py
```

**Example Run:**

```text
Enter the first number: 48
Enter the second number: 18
GCD: 6
```

---

### Lab 17: Remove Even Numbers from a List (`01_Actual_Lab_Problems/17.py`)

Creates a new list containing only the odd numbers from the input list.

```bash
python3 01_Actual_Lab_Problems/17.py
```

**Example Run:**

```text
Enter numbers separated by spaces: 1 2 3 4 5 6
List after removing even numbers: [1, 3, 5]
```

---

### Lab 18: Factorial Using a Function (`01_Actual_Lab_Problems/18.py`)

Defines a function to calculate the factorial of a non-negative integer.

```bash
python3 01_Actual_Lab_Problems/18.py
```

### Lab 19: Fibonacci Series (`01_Actual_Lab_Problems/19.py`)

Reads the number of terms and displays that many Fibonacci numbers.

```bash
python3 01_Actual_Lab_Problems/19.py
```

### Lab 20: Character Frequency (`01_Actual_Lab_Problems/20.py`)

Counts each character in the input string using a dictionary.

```bash
python3 01_Actual_Lab_Problems/20.py
```

### Lab 21: Add String Suffix (`01_Actual_Lab_Problems/21.py`)

Appends `ing` to the input string, or appends `ly` when the string already ends in `ing`.

```bash
python3 01_Actual_Lab_Problems/21.py
```

### Lab 22: Nested-Loop Star Pattern (`01_Actual_Lab_Problems/22.py`)

Prints the fixed five-row ascending and descending star pattern using nested loops.

```bash
python3 01_Actual_Lab_Problems/22.py
```

### Lab 23: Graphics Package (`01_Actual_Lab_Problems/23.py`)

Uses the `graphics` package modules for rectangle, circle, cuboid, and sphere calculations. It demonstrates module, selective, and wildcard imports; the 3D subpackage is loaded dynamically because its required name contains a hyphen.

```bash
python3 01_Actual_Lab_Problems/23.py
```

### Lab 24: Bank Account (`01_Actual_Lab_Problems/24.py`)

Creates a bank account with a constructor, then performs and reports a deposit and withdrawal.

```bash
python3 01_Actual_Lab_Problems/24.py
```

### Lab 25: Time Addition (`01_Actual_Lab_Problems/25.py`)

Adds two times using private attributes and an overloaded `+` operator.

```bash
python3 01_Actual_Lab_Problems/25.py
```

### Lab 26: Publisher, Book, Python (`01_Actual_Lab_Problems/26.py`)

Displays Python book details through a three-level inheritance hierarchy, base-class constructor invocation, and method overriding.

```bash
python3 01_Actual_Lab_Problems/26.py
```

### Lab 27: Copy Odd Lines Between Files (`01_Actual_Lab_Problems/27.py`)

Copies all odd-numbered lines from a user-specified source file into a destination file.

```bash
python3 01_Actual_Lab_Problems/27.py
```

### Lab 28: Read CSV Rows as Lists (`01_Actual_Lab_Problems/28.py`)

Reads each row from a given CSV file using `csv.reader` and prints it as a list of strings.

```bash
python3 01_Actual_Lab_Problems/28.py
```

### Lab 29: Read Specific CSV Columns (`01_Actual_Lab_Problems/29.py`)

Displays available CSV column headers via `csv.DictReader`, prompts for comma-separated column names, and prints the selected column values for each row.

```bash
python3 01_Actual_Lab_Problems/29.py
```

### Lab 30: Write & Read Dictionary CSV (`01_Actual_Lab_Problems/30.py`)

Builds a Python dictionary from user input, writes it to a CSV file with `csv.DictWriter`, then reads back and prints each row using `csv.DictReader`.

```bash
python3 01_Actual_Lab_Problems/30.py
```

---

## Repository Structure

```text
CET_MCA_1st_Sem_Python_Programming/
├── 01_Actual_Lab_Problems/   # Record-bound lab programs for submission
│   ├── 01.py             # Circle area and perimeter with pi=3.14
│   ├── 02.py             # Swap two numbers via tuple unpacking
│   ├── 03.py             # Largest of three with equality guard
│   ├── 04.py             # Arithmetic operators via match with zero-division guard
│   ├── 05.py             # Multiplication table printer
│   ├── 06.py             # Sum of first 100 even numbers (while loop)
│   ├── 07.py             # Factorial via iterative loop
│   ├── 08.py             # Digit counter with floor division
│   ├── 09.py             # Gregorian leap-year checker
│   ├── 10.py             # Quadratic real-roots solver
│   ├── 11.py             # Swap first and last character of a string
│   ├── 12.py             # First and last colors from comma-separated input
│   ├── 13.py             # Merge two strings by swapping characters at matching positions
│   ├── 14.py             # Sort dictionary keys in ascending and descending order
│   ├── 15.py             # Merge two dictionaries via copy and update
│   ├── 16.py             # Find the GCD of two integers with Euclidean algorithm
│   ├── 17.py             # Remove even numbers from a list
│   ├── 18.py             # Factorial using a function
│   ├── 19.py             # Fibonacci series
│   ├── 20.py             # Character frequency in a string
│   ├── 21.py             # Add ing or ly suffix to a string
│   ├── 22.py             # Nested-loop ascending and descending star pattern
│   ├── 23.py             # Import and use the graphics package
│   ├── 24.py             # Bank account deposit and withdrawal
│   ├── 25.py             # Add times with private attributes and overloaded +
│   ├── 26.py             # Publisher, Book, Python inheritance example
│   ├── 27.py             # Copy odd-numbered lines from one file to another
│   ├── 28.py             # Read CSV rows and print each as a list of strings
│   ├── 29.py             # Read and print selected columns from a CSV file
│   ├── 30.py             # Write a dictionary to CSV, read it back, and display
│   └── graphics/
│       ├── __init__.py
│       ├── rectangle.py
│       ├── circle.py
│       └── 3D-graphics/
│           ├── __init__.py
│           ├── cuboid.py
│           └── sphere.py
├── 02_Playground/            # Theory-class practice and concept exploration (not for records)
│   ├── 1.py              # Email parser and domain/extension validator
│   ├── 2.py              # Shopping cart price and discount calculator
│   ├── 3.py              # String manipulation and built-in methods practice
│   ├── 4.py              # List operations — sort, reverse, insert, remove, pop, clear, digit extract, binary
│   ├── 5.py              # Dictionary & matrix — create, lookup, delete, merge, update, swap, sort, 1D/2D/3D pure-Python matrices
│   ├── 6.py              # Tournament points — parse scores, count W/D/L, calculate points, build summary dict
│   ├── 7.py              # Star pattern — increasing/decreasing stars via loops and string repetition
│   ├── 8.py              # GCD calculator — Euclidean algorithm with modulo and tuple unpacking
│   ├── 9.py              # Character frequency — dictionary tally of string characters
│   ├── 10.py             # Fibonacci series — iterative generation with tuple swap
│   ├── 11.py             # n+nn+nnn expression — string repetition and type conversion
│   ├── 12.py             # Longest word — split input and max by key length
│   └── 13.py             # Area calculator — lambda functions for square/rectangle/triangle
├── pyproject.toml    # uv project metadata (requires-python >=3.14)
├── uv.lock           # Locked dependency graph
├── .python-version   # Python 3.14 pin
└── README.md         # Repository documentation and program guide
```
