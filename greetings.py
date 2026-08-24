def get_user_name() -> str:
    """Prompts the user for their name and returns it.
    Ensures the name is not empty.
    """
    while True:
        name = input("Assistant: Hi! I'm Mini Alexa. What's your name?\nYou: ").strip()
        if name:
            return name
        print("Assistant: Please enter a valid name so I know what to call you!")

def build_greeting(name: str) -> str:
    """Builds a greeting message using the user's name."""
    return f"Assistant: Nice to meet you, {name}! Type 'help' to see what I can do."
