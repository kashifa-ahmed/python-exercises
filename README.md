# Python Exercises

A collection of exercises to practice Python fundamentals through test-driven development (TDD).

## Prerequisites

- Python 3.9 or higher
- pip

## Setup

```bash
# Clone the repository
git clone <repo-url>
cd python-exercises

# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate   # On macOS/Linux
# venv\Scripts\activate    # On Windows

# Install dependencies
pip install -r requirements.txt
```

## How to Use

Each exercise contains test files with placeholder values (`______`) that you need to replace with working Python code.

1. Navigate to an exercise directory
2. Run the tests: `pytest tests/ -v`
3. The first test is enabled; the rest are marked with `@pytest.mark.skip`
4. Make the first test pass by replacing `______` with the correct code
5. Remove the `@pytest.mark.skip` decorator from the next test
6. Repeat until all tests pass

### Running a single test file

```bash
pytest data_types/strings/tests/test_strings.py -v
```

## Exercise Order

1. `data_types/strings` - String methods and manipulation
2. `data_types/ints_and_floats` - Numeric operations
3. `data_types/collections` - Lists, dictionaries, and nested collections
4. `data_types/collections/advanced_nested_collections` - Complex nested data structures
