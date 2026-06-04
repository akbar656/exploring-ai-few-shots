#choose one provider by importing it:
#change groq --> hf to use hugging face api
#change hf --> groq to use groq api
from GROQ import generate_response
#from groq import generate_response

def reinforcement_learning_activity():
    print("\n=== REINFORCEMENT LEARNING ACTIVITY ===\n")
    prompt = input("Enter a prompt for the AI mdel (e.g., 'Describe the lion).strip()")
    if not prompt:
        print("Please enter a promt to run the activity")
        return
    initial_response = generate_response(prompt, temperature=0.3, max_tokens=1024)
    print(f"\n Initial Ai Response: {initial_response}")
     
    #rating + feeback(simulated RL)
    try:
        rating=input(input)("Rate the reason from 1 (bad)5 (good):".strip())
        if rating < 1 or rating> 5:
            print("Invalid rating. Using3.")
            rating=3
    except ValueError:
        print("Invalid rating Using 3.")
        rating=3
    
    feedback = input("Provice feeback for improvement: ").strip()
    improved_response = f"{initial_response} (Improved with your feedback: {feedback})"
    print(f"\nImproved Ai Response: {improved_response}")

    print("\nReflection:")
    print("1 How did the model response improve with feeback?")
    print("2 How does reinforcement learning help AI to improve its performance over time")

def role_based_prompt_activity():
    print("\n === ROLE-BASES PROMPTS ACTIVITY===\n")
    category= input("Enter a catagory (e.g, science, history, math): ").strip()
    item = input(f"Enter a specific {category} topic (e.g., 'photosynthesis' for science)").strip()

    if not category or not item:
        print("Please fill in both fields to run the activity.")
        return
    teacher_prompt= f"You are a teacher. Explain {iten} in simple terms"
    expert_prompt=f"Your are an expert in {category}. Explain {item} in a detailed, technical manner"

    teacher_prompt= generate_response(teacher_prompt, temperature=0.3, max_tokens=1024)
    expert_prompt=generate_response(expert_prompt,temperature=0.3, max_tokens=1024)

    print(f"\n--- Teacher's Perspective---\n{teacher_prompt}")
    print(f"\n---Experts's Perspective---\n{expert_prompt}")

    print("\nReflection")
    print("1 how did the AI's response differ between the teacher's  and expert's perspective?")
    print("2 How can role-based prompts help tailor AI response for different contexts?")

    def run_activity():
        print("\n=== AI Learning Activity===")
        print("Chose an activity:")
        print("(1) Reinforcemnt learning")
        print("(2) Role-Based prompts")
        choice = input(",").strip()
        if choice == "1":
            reinforcement_learning_activity()
        elif choice == 2:
            role_based_prompt_activity()
        else:
            print("invalid choice please choose 1 or 2")

if __name__=="__main__":
    run_activity()