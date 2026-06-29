# ui.py

from models import UserProfile, GameResult, Question


class UI:
    @staticmethod
    def _line(char="═", width=45):
        print(char * width)

    @staticmethod
    def _title(text: str):
        UI._line()
        print(f"{'  ' + text:^45}")
        UI._line()

    @staticmethod
    def show_welcome():
        print()
        UI._title("🎓  Quiz Game  —  Step 2")
        print("  Math ")
        UI._line("─")

    @staticmethod
    def get_user_profile() -> UserProfile:
        print("\n  Enter Your Details")
        UI._line("─")

        while True:
            name = input("  Your Name  : ").strip()
            if name:
                break
            print("  Name cannot be empty!")

        while True:
            try:
                age = int(input("  Your Age   : "))
                if 1 <= age <= 100:
                    break
                print(" Enter a valid age (1 to 100)")
            except ValueError:
                print("  Age must be a number!")

        print("\n  Select Mode:")
        print("  1.  Easy    — 10 sec per question")
        print("  2.  Medium  —  6 sec per question")
        print("  3.  Hard    —  3 sec per question")

        MODES = {'1': 'easy', '2': 'medium', '3': 'hard'}
        while True:
            ch = input("  Choice (1/2/3) : ").strip()
            if ch in MODES:
                mode = MODES[ch]
                break
            print("    Enter 1, 2 or 3!")

        print("\n   Select Game Duration:")
        print("  1.  3 Minutes")
        print("  2.  5 Minutes")
        print("  3.  Unlimited")

        DURATIONS = {'1': 3, '2': 5, '3': None}
        while True:
            ch = input("  Choice (1/2/3) : ").strip()
            if ch in DURATIONS:
                duration = DURATIONS[ch]
                break
            print("   Enter 1, 2 or 3!")

        print("\n   Select Category:")
        print("  1.  Math")
        print("  2.  General Knowledge (GK)")
        print("  3.  MCQ")
        print("  4.  Mixed  (all categories random)")

        CATEGORIES = {'1': 'math', '2': 'gk', '3': 'mcq', '4': 'mixed'}
        while True:
            ch = input("  Choice (1/2/3/4) : ").strip()
            if ch in CATEGORIES:
                category = CATEGORIES[ch]
                break
            print("   Enter 1, 2, 3 or 4!")

        profile          = UserProfile(name=name, age=age, mode=mode, duration=duration)
        profile.category = category
        return profile


    @staticmethod
    def show_question(question: Question):
        print(f"\n  ❓  {question.text}\n")

        if question.category == 'mcq' and question.options:
            for i, opt in enumerate(question.options, 1):
                print(f"  {i}.  {opt}")
            print()

    @staticmethod
    def get_answer_prompt(question: Question) -> str:
        if question.category == 'mcq':
            return "  Answer (1/2/3/4): "
        return "  Answer: "

    @staticmethod
    def show_result(result: GameResult):

        m, s = divmod(int(result.time_played), 60)
        pct  = result.get_percentage()

        print()
        UI._title("📊  Game Result")
        print(f"  👤  Player          : {result.player_name}")
        print(f"  ❓  Total Questions : {result.total_questions}")
        print(f"  ✅  Correct         : {result.correct_answers}")
        print(f"  ❌  Wrong           : {result.total_questions - result.correct_answers}")
        print(f"  📈  Percentage      : {pct}%")
        print(f"  ⏱️   Time Played     : {m:02d}:{s:02d}")
        UI._line("─")

        if pct == 100:
            print("  🏆  Perfect Score! Outstanding!")
        elif pct >= 80:
            print("  🌟  Great job!")
        elif pct >= 50:
            print("  👍  Not bad, keep practicing!")
        else:
            print("  💪  Don't give up, keep trying!")

        UI._line()

    @staticmethod
    def ask_replay() -> bool:
        while True:
            ch = input("\n  🔄  Play again? (y / n) : ").strip().lower()
            if ch in ('y', 'n'):
                return ch == 'y'
            print("  Enter y or n!")
