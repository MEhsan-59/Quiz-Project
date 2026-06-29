# timer.py

import threading
import time


class QuestionTimer:

    def __init__(self, seconds: int):
        self.seconds = seconds

    def get_input(self, prompt: str):
        answer = [None]
        answered = threading.Event()

        def _ask():
            try:
                answer[0] = input(prompt)
                answered.set()
            except Exception:
                answered.set()

        thread = threading.Thread(target=_ask)
        thread.daemon = True
        thread.start()

        answered.wait(timeout=self.seconds)

        if not answered.is_set() or answer[0] is None:
            print(f"\n  ⌛  Time's up! ({self.seconds}s)")
            return None

        return answer[0]


class GameTimer:

    def __init__(self, duration_seconds):
        self.duration = duration_seconds
        self._start = None

    def start(self):
        self._start = time.time()

    def elapsed(self) -> float:
        return time.time() - self._start

    def remaining(self):
        if self.duration is None:
            return None
        left = self.duration - self.elapsed()
        return max(0.0, left)

    def is_expired(self) -> bool:
        if self.duration is None:
            return False
        return self.elapsed() >= self.duration