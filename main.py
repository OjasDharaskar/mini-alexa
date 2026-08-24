import sys
import greetings
import datetime_utils
import calculator
import content
import game
import ai_concepts
import help_menu

def main():
    print("===========================================")
    print("      MINI ALEXA - VIRTUAL ASSISTANT")
    print("===========================================")
    
    try:
        name = greetings.get_user_name()
        print(greetings.build_greeting(name))
        print("===========================================")
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
            except (KeyboardInterrupt, EOFError):
                print(f"\nAssistant: Goodbye, {name}! Have a great day.")
                break
                
            if not user_input:
                continue
                
            command = user_input.lower()
            
            if "exit" in command or "quit" in command or "bye" in command:
                print(f"Assistant: Goodbye, {name}! Have a great day.")
                break
            elif "help" in command:
                help_menu.print_help()
            elif "time" in command:
                print(f"Assistant: {datetime_utils.get_current_time()}")
            elif "date" in command:
                print(f"Assistant: {datetime_utils.get_current_date()}")
            elif "calculate" in command:
                res = calculator.handle_calculator(user_input)
                print(f"Assistant: {res}")
            elif "joke" in command:
                print(f"Assistant: {content.get_random_joke()}")
            elif "quote" in command:
                print(f"Assistant: {content.get_random_quote()}")
            elif "fact" in command:
                print(f"Assistant: {content.get_random_fact()}")
            elif "game" in command:
                game.play_guessing_game()
            elif "recommend" in command:
                print(ai_concepts.recommend_activity())
            elif "perceptron" in command:
                ai_concepts.perceptron_demo()
            else:
                print(f"Assistant: I'm not sure I understood that, {name} - type 'help' to see what I can do.")
                
    except Exception as e:
        print(f"\nAssistant: A system error occurred: {e}.")
        sys.exit(1)

if __name__ == "__main__":
    main()
