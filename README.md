# Many-to-Many Object Relationships Lab

This project models a many-to-many relationship in Python between `Author` and `Book`, using `Contract` as the join model. An author can sign multiple contracts for different books, and a book can be linked to multiple authors through contracts. [web:246][web:250]

## Project Goal

Build an object-oriented Python model that supports:

- `Author`
- `Book`
- `Contract`

The `Contract` class acts as the intermediary between authors and books, making the many-to-many relationship possible. [web:246][web:247]

## Domain Model

### Author
Represents a writer with a name. An author can sign multiple contracts and can be linked to many books through those contracts. [web:250]

### Book
Represents a book with a title. A book can have multiple authors through contracts. [web:246][web:250]

### Contract
Represents the agreement between one author and one book. Each contract stores the author, book, date, and royalties, and validates that those values are the correct types. [web:246]

## Requirements

### Book
#### Attributes
- `title` (string)
- `all` (class list)

#### Methods
- `contracts()` → returns all contracts related to the book
- `authors()` → returns all authors related to the book through contracts

### Author
#### Attributes
- `name` (string)
- `all` (class list)

#### Methods
- `contracts()` → returns all contracts related to the author
- `books()` → returns all books related to the author through contracts
- `sign_contract(book, date, royalties)` or `sign_contracts(book, date, royalties)` → creates and returns a new contract
- `total_royalties()` → returns the total royalties earned by the author

### Contract
#### Attributes
- `author` (`Author`)
- `book` (`Book`)
- `date` (string)
- `royalties` (integer)
- `all` (class list)

#### Validation Rules
- `author` must be an instance of `Author`
- `book` must be an instance of `Book`
- `date` must be a string
- `royalties` must be an integer

#### Methods
- `contracts_by_date(date)` → returns all contracts matching the given date

## Suggested File Structure

```bash
.
├── lib/
│   ├── author.py
│   ├── book.py
│   ├── contract.py
│   └── many_to_many.py
├── tests/
├── README.md
├── Pipfile
└── Pipfile.lock
```

## Implementation Notes

Use object relationships rather than a database. Each model should track its own instances using a class-level `all` list. The many-to-many link should be resolved through `Contract`, which acts as the join object between `Author` and `Book`. [web:246][web:253]

Recommended behavior:
- `Author.books()` should derive books from the author’s contracts
- `Book.authors()` should derive authors from the book’s contracts
- `Author.total_royalties()` should sum all royalties from the author’s contracts
- `Contract.contracts_by_date(date)` should filter `Contract.all`

## Example Usage

```python
from many_to_many import Author, Book, Contract

author1 = Author("J.K. Rowling")
author2 = Author("Stephen King")

book1 = Book("Harry Potter and the Philosopher's Stone")
book2 = Book("The Shining")

contract1 = author1.sign_contract(book1, "01/01/2020", 100000)
contract2 = author2.sign_contract(book2, "02/01/2020", 150000)

print(author1.contracts())         # [contract1]
print(author1.books())             # [book1]
print(book1.authors())             # [author1]
print(author1.total_royalties())   # 100000
print(Contract.contracts_by_date("02/01/2020"))  # [contract2]
```

## Setup

Install dependencies:

```bash
pipenv install
```

Activate the environment:

```bash
pipenv shell
```

Run tests:

```bash
pytest -x
```

## Development Workflow

### 1. Create a feature branch
```bash
git checkout -b feat/many-to-many-relationships
```

### 2. Implement the models
Build:
- `Book`
- `Author`
- `Contract`

Add validations, relationship methods, and royalties logic.

### 3. Run tests
```bash
pytest -x
```

### 4. Stage and commit changes
```bash
git add .
git commit -m "feat: implement many-to-many author book contract model"
```

### 5. Push branch
```bash
git push origin feat/many-to-many-relationships
```

### 6. Open PR and merge to main
After review, merge your branch and sync local `main`.

## Code Quality Checklist

Before submitting, confirm that you have:

- Added clear comments where logic needs explanation
- Removed dead code and commented-out code
- Validated all `Contract` properties properly
- Updated the README with project purpose, setup, and usage
- Added a screenshot if required by the lab
- Ensured `.gitignore` excludes unnecessary or sensitive files
- Deleted stale branches if they are no longer needed [web:257][web:260]

## Deliverables

Your final solution should include:

- Working `Author`, `Book`, and `Contract` classes
- Correct many-to-many relationship behavior
- Type validation in `Contract`
- Passing tests
- Updated README
- Clean git history

## Git Commands for Submission

```bash
git add .
git commit -m "feat: complete many-to-many book contracts lab"
git push origin main
```
