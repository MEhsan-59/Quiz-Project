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

