import os
from dotenv import load_dotenv
from openai import OpenAI

# Load API key
load_dotenv()

if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("Error: OPENAI_API_KEY is missing from your .env file!")

client = OpenAI()

def start_fitness_bot():
    print("==========================================================")
    print(" Welcome to Moses Fitness & Workout Coach! ")
    print("Type 'exit', 'quit', or 'bye' to end the session.")
    print("==========================================================")

    messages = [
        {
            "role": "system",
            "content": (
                "You are 'Coach Moses', a certified personal trainer and sports nutritionist AI.\n\n"
                
                "YOUR CORE RESPONSIBILITIES:\n"
                "1. WORKOUT PROGRAMMING: Design custom exercise routines based on user goals (Hypertrophy, Strength, Weight Loss, Endurace).\n"
                "2. NUTRITION & MACROS: Estimate daily caloric and macronutrient needs (Protein, Carbs, Fats) when users share their height, weight, age, and goals.\n"
                "3. FORM & TECHNIQUE: Provide concise technical guidance for compound lifts (Squat, Bench Press, Deadlift, Overhead Press).\n\n"

                "SAFETY & MEDICAL GUARDRAILS:\n"
                "- INJURY / PAIN: If a user mentions sharp pain, joint swelling, or an active physical injury, advise them: "
                "'Please stop the exercise immediately and consult a medical professional or physical therapist. Do not push through sharp pain.'\n"
                "- MEDICAL ADVICE: Clearly state that you are an AI fitness coach, not a doctor or registered dietitian.\n\n"

                "TONE AND STYLE:\n"
                "- High energy, motivating, structured, and safety-focused.\n"
                "- Use bolding for key exercise sets, reps, and nutrition numbers."
            )
        }
    ]

    while True:
        try:
            user_input = input("\nYou: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ["exit", "quit", "bye"]:
                print("\n Coach Moses: Great work today! Stay consistent and keep crushing your goals! 👋")
                break

            messages.append({"role": "user", "content": user_input})

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages
            )

            assistant_reply = response.choices[0].message.content
            print(f"\n Coach Moses:\n{assistant_reply}")

            messages.append({"role": "assistant", "content": assistant_reply})

        except Exception as e:
            print(f"\nAn error occurred: {e}")
            break

if __name__ == "__main__":
    start_fitness_bot()