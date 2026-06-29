# models.py

class UserProfile:

    MODE_TIMES = {
        'easy': 10,
        'medium': 6,
        'hard': 3
    }

    def __init__(self, name: str, age: int, mode: str, duration):
        self.name = name
        self.age = age
        self.mode = mode
        self.duration = duration

    def get_question_time(self) -> int:
        return self.MODE_TIMES[self.mode]

    def get_game_duration(self):
        if self.duration is None:
            return None
        return self.duration * 60

    def get_decrease_interval(self) -> float:
        dur = self.get_game_duration()
        if dur is None:
            return None
        return dur / 10


class Question:

    def __init__(self, text: str, answer, category: str = 'math', options=None):
        self.text = text
        self.answer = answer
        self.category = category
        self.options = options


class GameResult:

    def __init__(self, player_name: str, total_questions: int,
                 correct_answers: int, time_played: float):
        self.player_name = player_name
        self.total_questions = total_questions
        self.correct_answers = correct_answers
        self.time_played = time_played

    def get_percentage(self) -> float:
        if self.total_questions == 0:
            return 0.0
        return round((self.correct_answers / self.total_questions) * 100, 1)