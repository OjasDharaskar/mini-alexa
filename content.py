import random

QUOTES = [
    "The only way to do great work is to love what you do. - Steve Jobs",
    "Success is not final, failure is not fatal: it is the courage to continue that counts. - Winston Churchill",
    "Believe you can and you're halfway there. - Theodore Roosevelt",
    "It always seems impossible until it's done. - Nelson Mandela",
    "Don't watch the clock; do what it does. Keep going. - Sam Levenson",
    "Act as if what you do makes a difference. It does. - William James"
]

JOKES = [
    "Why did the developer go broke? Because they used up all their cache.",
    "Why do programmers wear glasses? Because they can't C#.",
    "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
    "There are 10 types of people in the world: those who understand binary, and those who don't.",
    "What do you call a programmer from Finland? Nerdic.",
    "Why do Python programmers prefer using spaces over tabs? Because they like to keep their space."
]

FACTS = [
    "The first computer bug was an actual real moth found trapped in a relay by Grace Hopper in 1947.",
    "Python was named after the British comedy group 'Monty Python', not the snake.",
    "The first automated digital computer, the ENIAC, weighed more than 27 tons and took up 1,800 square feet.",
    "Ada Lovelace is widely recognized as the world's first computer programmer for her work on Babbage's Analytical Engine.",
    "CAPTCHA stands for 'Completely Automated Public Turing test to tell Computers and Humans Apart'.",
    "The first computer mouse was invented by Douglas Engelbart in 1964 and was made of wood."
]

def get_random_quote() -> str:
    """Returns a random motivational quote from the predefined list."""
    return random.choice(QUOTES)

def get_random_joke() -> str:
    """Returns a random developer joke from the predefined list."""
    return random.choice(JOKES)

def get_random_fact() -> str:
    """Returns a random interesting fact from the predefined list."""
    return random.choice(FACTS)
