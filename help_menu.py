def print_help() -> None:
    """Prints a formatted menu containing all supported commands and their descriptions."""
    help_text = """
Assistant: Here are the commands you can type:
  - help        : Show this help menu listing all commands.
  - time        : Show the current system time.
  - date        : Show the current system date.
  - calculate   : Do an arithmetic calculation (e.g. calculate 12 + 8).
  - quote       : Get a random motivational quote.
  - joke        : Hear a funny developer joke.
  - fact        : Learn a random computer science fact.
  - game        : Play a number guessing game.
  - recommend   : Get a rule-based activity recommendation.
  - perceptron  : Run a demonstration of a simplified artificial neuron.
  - exit        : Exit the program gracefully (aliases: quit, bye).
"""
    print(help_text.strip())
