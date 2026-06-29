# question_bank.py

import random
import json
import os
from models import Question


class MathQuestionBank:
    def __init__(self, age: int):
        self.age = age
        self._setup_by_age()

    def _setup_by_age(self):
        if self.age < 5:
            self.num_range  = (1, 9)
            self.operations = ['+', '-']
        elif self.age < 10:
            self.num_range  = (1, 50)
            self.operations = ['+', '-', '*']
        else:
            self.num_range  = (1, 100)
            self.operations = ['+', '-', '*']

    def generate(self) -> Question:
        a  = random.randint(*self.num_range)
        b  = random.randint(*self.num_range)
        op = random.choice(self.operations)
        if op == '-' and a < b:
            a, b = b, a

        if op == '+':   answer = a + b
        elif op == '-': answer = a - b
        else:           answer = a * b

        return Question(text=f"  {a}  {op}  {b}  =  ?",
                        answer=answer, category='math')


class GKQuestionBank:
    def __init__(self, json_path: str = "questions.json"):
        self.questions = self._load(json_path)

        self._asked = []

    def _load(self, path: str) -> list[Question]:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            questions = []
            for item in data.get('gk', []):
                questions.append(Question(
                    text     = item['question'],
                    answer   = item['answer'],
                    category = 'gk'
                ))
            return questions

        except FileNotFoundError:
            print(f"  ⚠️  questions.json not found!")
            return []

    def generate(self) -> Question | None:
        remaining = [q for q in self.questions if q not in self._asked]

        if not remaining:
            self._asked.clear()
            remaining = self.questions

        if not remaining:
            return None

        q = random.choice(remaining)
        self._asked.append(q)
        return q


class MCQQuestionBank:
    def __init__(self, json_path: str = "questions.json"):
        self.questions = self._load(json_path)
        self._asked    = []

    def _load(self, path: str) -> list[Question]:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            questions = []
            for item in data.get('mcq', []):
                questions.append(Question(
                    text     = item['question'],
                    answer   = item['answer'],
                    category = 'mcq',
                    options  = item['options']
                ))
            return questions

        except FileNotFoundError:
            print(f"  ⚠️  questions.json not found!")
            return []

    def generate(self) -> Question | None:
        remaining = [q for q in self.questions if q not in self._asked]

        if not remaining:
            self._asked.clear()
            remaining = self.questions

        if not remaining:
            return None

        q = random.choice(remaining)
        self._asked.append(q)
        return q


class MixedQuestionBank:
    def __init__(self, age: int, json_path: str = "questions.json"):
        
        self.banks = [
            MathQuestionBank(age),
            GKQuestionBank(json_path),
            MCQQuestionBank(json_path)
        ]

    def generate(self) -> Question:
        bank = random.choice(self.banks)
        q    = bank.generate()
        if q is None:
            q = self.banks[0].generate()
        return q
