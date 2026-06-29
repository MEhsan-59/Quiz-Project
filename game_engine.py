# game_engine.py
import time
from models import UserProfile, GameResult
from question_bank import MathQuestionBank, GKQuestionBank, MCQQuestionBank, MixedQuestionBank
from timer import QuestionTimer, GameTimer
from ui import UI


class GameEngine:

    MIN_Q_TIME = 1

    def __init__(self, user: UserProfile):
        self.user  = user
        self.score = 0
        self.total = 0

        self.q_bank = self._build_bank()

        self.g_timer = GameTimer(user.get_game_duration())

        base_q_time = user.get_question_time()

        cat = getattr(user, 'category', 'math')
        if cat in ('gk', 'mcq', 'mixed'):
            self.current_q_time = base_q_time * 2
        else:
            self.current_q_time = base_q_time

        dur = user.get_game_duration()
        self.decrease_interval = (dur / 10) if dur is not None else None
        self.last_decrease_at  = 0.0

        self.q_timer = QuestionTimer(self.current_q_time)

    def _build_bank(self):
        cat = getattr(self.user, 'category', 'math')

        if cat == 'math':
            return MathQuestionBank(self.user.age)
        elif cat == 'gk':
            return GKQuestionBank()
        elif cat == 'mcq':
            return MCQQuestionBank()
        else:  # mixed
            return MixedQuestionBank(self.user.age)


    def _maybe_decrease_q_time(self):
        if self.decrease_interval is None:
            return

        elapsed = self.g_timer.elapsed()
        if elapsed - self.last_decrease_at >= self.decrease_interval:
            if self.current_q_time > self.MIN_Q_TIME:
                self.current_q_time  -= 1
                self.q_timer.seconds  = self.current_q_time
                self.last_decrease_at = elapsed
                print(f"  ⚡  Speed up! Time per question: {self.current_q_time}s")

    def _header(self):
        print("\n" + "─" * 45)

        rem = self.g_timer.remaining()
        if rem is not None:
            m, s = divmod(int(rem), 60)
            print(f"  🕐  Game Time Left : {m:02d}:{s:02d}")
        else:
            e = int(self.g_timer.elapsed())
            print(f"  ⏱️   Time Elapsed   : {e}s")

        print(f"  📊  Score          : {self.score} / {self.total}")
        print(f"  ⚡  Time per Q     : {self.current_q_time}s")
        print("─" * 45)

    def _check_answer(self, user_ans: str, question) -> bool:
        if question.category == 'mcq':
            try:
                idx = int(user_ans.strip()) - 1
                if 0 <= idx < len(question.options):
                    selected = question.options[idx]
                    return selected.strip().lower() == question.answer.strip().lower()
            except (ValueError, TypeError):
                pass
            return user_ans.strip().lower() == question.answer.strip().lower()

        elif question.category == 'gk':
            return user_ans.strip().lower() == question.answer.strip().lower()

        else:
            try:
                return int(user_ans.strip()) == question.answer
            except (ValueError, AttributeError):
                return False

    def run(self) -> GameResult:

        cat = getattr(self.user, 'category', 'math').upper()
        print(f"\n  🎮  Game On! Welcome {self.user.name}!")

        dur = self.user.get_game_duration()
        if dur:
            print(f"  ⏰  Game Duration   : {self.user.duration} min")
            print(f"  📉  Time decreases : every {self.decrease_interval:.0f}s")
        else:
            print(f"  ♾️   Game Duration  : Unlimited")

        print(f"  🎯  Mode           : {self.user.mode.upper()}")
        print(f"  📚  Category       : {cat}")
        print(f"  ⚡  Starting Q time: {self.current_q_time}s")
        input("\n  ▶️   Press Enter to Start...")
        self.g_timer.start()
        end_reason = ""

        while True:

            if self.g_timer.is_expired():
                print("\n  ⏰  Game time is up!")
                end_reason = "Time Over"
                break

            self._maybe_decrease_q_time()

            question = self.q_bank.generate()
            if question is None:
                print("\n  ⚠️  No questions available!")
                break

            self._header()
            UI.show_question(question)

            prompt   = UI.get_answer_prompt(question)
            user_ans = self.q_timer.get_input(prompt)
            self.total += 1

            if user_ans is None:
                print("  ❌  Too slow! Game Over.")
                end_reason = "Timeout"
                break

            if self._check_answer(user_ans, question):
                self.score += 1
                print(f"  ✅  Correct!")
            else:
                if question.category == 'mcq':
                    print(f"  ❌  Wrong! Correct answer: {question.answer}")
                else:
                    print(f"  ❌  Wrong! Correct answer: {question.answer}")

            time.sleep(0.7)

        print(f"\n  [ {end_reason} ]")
        return GameResult(
            player_name     = self.user.name,
            total_questions = self.total,
            correct_answers = self.score,
            time_played     = self.g_timer.elapsed()
        )
