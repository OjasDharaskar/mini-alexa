from datetime import datetime

def recommend_activity(hour: int = None) -> str:
    """Recommends an activity based on the hour of the day (0-23)
    using simple rule-based decision trees.
    """
    if hour is None:
        hour = datetime.now().hour
        
    if 5 <= hour < 9:
        activity = "Have a healthy breakfast and stretch!"
    elif 9 <= hour < 12:
        activity = "Time for focused work or study."
    elif 12 <= hour < 14:
        activity = "Grab some lunch and take a short walk."
    elif 14 <= hour < 17:
        activity = "Continue with your tasks or attend meetings."
    elif 17 <= hour < 20:
        activity = "Unwind, exercise, or work on a hobby."
    elif 20 <= hour < 22:
        activity = "Have dinner and prepare for rest."
    else:
        activity = "Time to sleep and recharge!"
        
    return f"Assistant: Since it's hour {hour}, here is my rule-based recommendation: {activity}"

def perceptron_demo() -> None:
    """Runs a live interactive demonstration of an artificial neuron (Perceptron).
    Prompts the user for inputs, multiplies them by fixed weights, adds a bias,
    and applies a step activation function. Displays each forward propagation step.
    """
    print("\n--- SIMPLIFIED ARTIFICIAL NEURON (PERCEPTRON) DEMO ---")
    print("This demo calculates the output of a single perceptron unit using:")
    print("Formula: Output = Activation( (Input1 * Weight1) + (Input2 * Weight2) + (Input3 * Weight3) + Bias )")
    
    weights = [0.8, -0.5, 0.3]
    bias = -0.2
    
    print(f"\nConfiguration:")
    print(f"  - Weights: w1 = {weights[0]}, w2 = {weights[1]}, w3 = {weights[2]}")
    print(f"  - Bias: b = {bias}")
    print(f"  - Activation: Step Function (Output = 1 if sum > 0 else 0)\n")
    
    inputs = []
    for i in range(1, 4):
        while True:
            val_str = input(f"Enter numeric value for Input x{i}: ").strip()
            try:
                val = float(val_str)
                inputs.append(val)
                break
            except ValueError:
                print("Assistant: Please enter a valid number.")
                
    weighted_sum = sum(inputs[j] * weights[j] for j in range(3))
    total_sum = weighted_sum + bias
    
    output = 1 if total_sum > 0 else 0
    
    print("\n--- FORWARD PROPAGATION STEPS ---")
    print(f"Step 1 (Inputs): x = {inputs}")
    print(f"Step 2 (Weights & Bias): w = {weights}, b = {bias}")
    print("Step 3 (Weighted Sum):")
    for j in range(3):
        print(f"  - x{j+1} * w{j+1} = {inputs[j]:.2f} * {weights[j]:.2f} = {inputs[j]*weights[j]:.2f}")
    print(f"  - Sum of products = {weighted_sum:.2f}")
    print(f"  - Sum + Bias = {weighted_sum:.2f} + ({bias:.2f}) = {total_sum:.2f}")
    print(f"Step 4 (Activation): Step({total_sum:.2f})")
    print(f"Step 5 (Final Output): {output}")
    print("---------------------------------\n")
