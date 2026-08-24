# Mini Alexa - Virtual AI Assistant

A command-line based, rule-based offline virtual assistant developed in Python. Designed to run completely offline using the Python standard library.

## Features
- **Greetings & Name Capture**: Remembers your name and uses it to greet you.
- **Utility Commands**:
  - `time`: Displays the current local system time.
  - `date`: Displays the current local system date.
  - `calculate <expression>`: Performs basic arithmetic operations (+, -, *, /) with error handling.
- **Entertainment**:
  - `quote`: Returns a random motivational quote.
  - `joke`: Tells a funny developer joke.
  - `fact`: Shares a random computer science fact.
  - `game`: Starts a number guessing game.
- **AI Concept Demos**:
  - `recommend`: Recommends an activity based on the current hour of the day using rule-based logic.
  - `perceptron`: Live interactive demonstration of a single artificial neuron's forward propagation calculations.
- **System**:
  - `help`: Lists all available commands.
  - `exit`: Gracefully terminates the session.

## Installation & Running

Ensure you have Python 3 installed. Run the program using:

```bash
python main.py
```

If you are using `uv`:
```bash
uv run main.py
```

## Folder Structure
- `main.py`: Coordinator and entry point.
- `greetings.py`: Logic for welcoming user and capturing name.
- `datetime_utils.py`: Date/time utilities.
- `calculator.py`: Expression parser and evaluator.
- `content.py`: Quote, joke, and fact repositories.
- `game.py`: Number guessing game implementation.
- `ai_concepts.py`: Rule-based recommendation and perceptron demo.
- `help_menu.py`: Available commands formatting.
