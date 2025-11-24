from gtts import gTTS
import os
from playsound import playsound

# ---------------------- SPEAK FUNCTION ----------------------
def speak(text):
    tts = gTTS(text=text, lang='en')
    tts.save("speech.mp3")
    playsound("speech.mp3")
    os.remove("speech.mp3")


# ---------------------- START PROGRAM ----------------------
speak("Welcome to the gym plan program!!!")
print("""Welcome to the gym plan program!!!
Choose your fitness goal...
Muscle gain; Builds strength...
Fat loss; Burns fat...
Powerlifting; Improves squat, bench and deadlift...
""")

speak("""
Choose your fitness goal...
Muscle gain...
Fat loss...
Powerlifting...
""")

speak("Please enter your name.")
name = input("Enter your name: ")

print(f"Hello {name}, let's build your custom gym plan.")
speak(f"Hello {name}, let's build your custom gym plan.")

speak("What is your goal? Muscle gain, fat loss, or powerlifting?")
goal = input("What is your goal? (muscle gain / fat loss / powerlifting): ").lower()


# =======================================================================
# ========================== POWERLIFTING PLAN ===========================
# =======================================================================

if goal == "powerlifting":

    speak("What is your powerlifting level? Beginner, Intermediate or Advanced?")
    level = input("Enter your level (Beginner / Intermediate / Advanced): ").lower()

    speak("Please enter your current Squat.")
    squat = input("Current Squat (kg/lbs): ")

    speak("Please enter your current Bench Press.")
    bench = input("Current Bench Press (kg/lbs): ")

    speak("Please enter your current Deadlift.")
    deadlift = input("Current Deadlift (kg/lbs): ")

    # Progressive Weight Function
    def progressive_weight(max_lift, level, week):
        max_lift = float(max_lift)

        if level == "beginner":
            start_pct = 0.45
            increase = 0.025
        elif level == "intermediate":
            start_pct = 0.50
            increase = 0.03
        else:
            start_pct = 0.65
            increase = 0.035

        pct = start_pct + increase * (week - 1)
        return round(max_lift * pct, 1)

    plan = f"Progressive 4-Week Powerlifting Plan for {name} ({level.capitalize()}):\n\n"

    for week in range(1, 5):
        plan += f"================= Week {week} =================\n"
        plan += f"Day 1: Squat Focus\n"
        plan += f"- Back Squat: 3 x 8 @ {progressive_weight(squat, level, week)}\n"
        plan += "- Leg Press: 3 x 12\n- Hamstring Curls: 3 x 12\n\n"

        plan += f"Day 2: Bench Press Focus\n"
        plan += f"- Bench Press: 3 x 8 @ {progressive_weight(bench, level, week)}\n"
        plan += "- Dumbbell Press: 3 x 10\n- Triceps Pushdown: 3 x 12\n\n"

        plan += f"Day 3: Deadlift Focus\n"
        plan += f"- Deadlift: 3 x 5 @ {progressive_weight(deadlift, level, week)}\n"
        plan += "- Barbell Rows: 3 x 8\n- Lat Pulldown: 3 x 10\n\n"

        plan += "Day 4: Rest or Mobility\n\n"

    print(plan)
    speak(f"{name}, here is your progressive four week powerlifting plan.")



# =======================================================================
# ========================== MUSCLE GAIN PLAN ============================
# =======================================================================

elif goal == "muscle gain":

    speak("What is your training level?")
    level = input("Enter level (Beginner / Intermediate / Advanced): ").lower()

    speak("How many days per week can you train?")
    days = int(input("Training days per week (3/4/5/6): "))

    speak("Do you prefer push pull legs, upper lower, or full body?")
    style = input("Training style (ppl / upper and lower / full body): ").lower()

    plan_text = f"\nMuscle Gain Plan for {name} ({level.capitalize()})\n"
    plan_text += f"Training Days: {days}\n"
    plan_text += f"Training Style: {style}\n\n"

    # Full Body Plan
    if style == "full body":
        for day in range(1, days + 1):
            plan_text += f"Day {day}: Full Body Strength\n"
            plan_text += "- Barbell Squat: 4 x 6-8\n"
            plan_text += "- Bench Press: 4 x 6-8\n"
            plan_text += "- Deadlift or RDL: 3 x 6-8\n"
            plan_text += "- Lat Pulldown: 3 x 10\n"
            plan_text += "- Shoulder Press: 3 x 8-10\n"
            plan_text += "- Bicep Curls: 3 x 12\n"
            plan_text += "- Triceps Extensions: 3 x 12\n\n"

    # Push Pull Legs
    elif style == "ppl":
        weekly_cycle = ["Push", "Pull", "Legs"]
        for i in range(days):
            day_name = weekly_cycle[i % 3]
            plan_text += f"Day {i+1}: {day_name}\n"

            if day_name == "Push":
                plan_text += "Bench Press: 4 x 6-8\nShoulder Press: 3 x 8\nDips: 3 x 10\nTricep Pushdown: 3 x 12\n\n"
            elif day_name == "Pull":
                plan_text += "RDL/Deadlift: 4 x 6\nBarbell Row: 3 x 8\nLat Pulldown: 3 x 10\nBicep Curls: 3 x 12\n\n"
            else:
                plan_text += "Squat: 4 x 6-8\nLeg Press: 3 x 12\nLunges: 3 x 12\nCalf Raises: 3 x 15\n\n"

    # Upper Lower Split
    elif style == "upper and lower":
        for i in range(days):
            if i % 2 == 0:
                plan_text += f"Day {i+1}: Upper Body\n"
                plan_text += "Bench Press: 4 x 6-8\nBent Row: 4 x 8\nShoulder Press: 3 x 8\nLat Pulldown: 3 x 10\nBicep Curls: 3 x 12\nTriceps Extensions: 3 x 12\n\n"
            else:
                plan_text += f"Day {i+1}: Lower Body\n"
                plan_text += "Squat: 4 x 6-8\nRDL: 3 x 8\nLeg Press: 3 x 12\nHamstring Curl: 3 x 12\nCalf Raises: 3 x 15\n\n"

    print(plan_text)
    speak(f"{name}, here is your muscle gain program.")



# =======================================================================
# ============================= FAT LOSS PLAN ============================
# =======================================================================

elif goal == "fat loss":

    speak("How many days per week can you train?")
    days = int(input("Training days per week (3/4/5/6): "))

    speak("Do you prefer strength training, cardio, or mixed?")
    style = input("Choose style (strength / cardio / mixed): ").lower()

    plan_text = f"\nFat Loss Training Plan for {name}\n"
    plan_text += f"Training Days: {days}\n"
    plan_text += f"Training Style: {style}\n\n"

    if style == "strength":
        for day in range(1, days + 1):
            plan_text += f"Day {day}: Strength Fat Loss\n"
            plan_text += "Squats: 3 x 10-12\nBench Press: 3 x 10\nRDL: 3 x 10\nLat Pulldown: 3 x 12\nShoulder Press: 3 x 12\nFinish with 10 minutes incline treadmill\n\n"

    elif style == "cardio":
        for day in range(1, days + 1):
            plan_text += f"Day {day}: Cardio\n"
            plan_text += "20 min HIIT (30 sec sprint / 30 sec walk)\n15 min cycling\n10 min rowing\n10 min core work\n\n"

    elif style == "mixed":
        for day in range(1, days + 1):
            if day % 2 == 0:
                plan_text += f"Day {day}: Strength Day\n"
                plan_text += "Squat: 3 x 10\nBench Press: 3 x 10\nRow: 3 x 12\nLunges: 3 x 12\nCore Circuit: 5 min\n\n"
            else:
                plan_text += f"Day {day}: Cardio Day\n"
                plan_text += "15 min HIIT\n15 min bike\n5 min stair master\n\n"

    print(plan_text)
    speak(f"{name}, here is your fat loss plan.")



# =======================================================================
# ============================== INVALID ================================
# =======================================================================

else:
    print("Invalid goal. Please restart and choose muscle gain, fat loss, or powerlifting.")
    speak("Invalid goal chosen. Please restart the program.")
