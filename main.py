import tkinter as tk
from tkinter import messagebox
import json
import random
import os

# Project settings
APP_TITLE = "Pashto - Urdu Smart Quiz"
DATA_FILE = "quiz_data.json"
SCORE_FILE = "high_scores.json"

class SmartQuiz:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("850x600")
        self.root.configure(bg="#101827")
        self.root.resizable(False, False)

        self.score = 0
        self.question_number = 0
        self.questions = []
        self.current_question = None

        self.load_questions()
        self.show_home()

    def load_questions(self):
        if not os.path.exists(DATA_FILE):
            messagebox.showerror(
                "Missing file",
                "quiz_data.json was not found!"
            )
            self.questions = []
            return

        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                self.questions = json.load(file)
        except (json.JSONDecodeError, OSError):
            messagebox.showerror(
                "File error",
                "Could not read quiz_data.json."
            )
            self.questions = []

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_home(self):
        self.clear_screen()

        tk.Label(
            self.root,
            text="🌍 PASHTO - URDU SMART QUIZ",
            font=("Arial", 25, "bold"),
            fg="#38BDF8",
            bg="#101827"
        ).pack(pady=35)

        tk.Label(
            self.root,
            text="Learn Pashto and Urdu through fun challenges!",
            font=("Arial", 13),
            fg="white",
            bg="#101827"
        ).pack(pady=10)

        tk.Label(
            self.root,
            text="Choose your quiz direction",
            font=("Arial", 15, "bold"),
            fg="white",
            bg="#101827"
        ).pack(pady=20)

        self.direction = tk.StringVar(value="Pashto to Urdu")

        for option in ["Pashto to Urdu", "Urdu to Pashto"]:
            tk.Radiobutton(
                self.root,
                text=option,
                variable=self.direction,
                value=option,
                font=("Arial", 13),
                fg="white",
                bg="#101827",
                selectcolor="#263449",
                activebackground="#101827",
                activeforeground="white"
            ).pack(pady=5)

        tk.Label(
            self.root,
            text="Select difficulty",
            font=("Arial", 14, "bold"),
            fg="white",
            bg="#101827"
        ).pack(pady=15)

        self.difficulty = tk.StringVar(value="All")

        tk.OptionMenu(
            self.root,
            self.difficulty,
            "All", "Easy", "Medium", "Hard"
        ).pack()

        tk.Button(
            self.root,
            text="START QUIZ",
            font=("Arial", 16, "bold"),
            bg="#0EA5E9",
            fg="white",
            width=18,
            command=self.start_quiz
        ).pack(pady=35)

    def start_quiz(self):
        if not self.questions:
            messagebox.showerror(
                "No questions",
                "Please add questions to quiz_data.json first."
            )
            return

        selected = [
            q for q in self.questions
            if self.difficulty.get() == "All"
            or q.get("difficulty", "").lower()
            == self.difficulty.get().lower()
        ]

        if not selected:
            messagebox.showwarning(
                "No questions",
                "No questions found for this difficulty."
            )
            return

        self.questions = random.sample(
            selected, min(10, len(selected))
        )

        self.score = 0
        self.question_number = 0
        self.show_question()

    def show_question(self):
        self.clear_screen()

        if self.question_number >= len(self.questions):
            self.show_result()
            return

        self.current_question = self.questions[
            self.question_number
        ]

        question = self.current_question

        if self.direction.get() == "Pashto to Urdu":
            prompt = question["pashto"]
            correct = question["urdu"]
        else:
            prompt = question["urdu"]
            correct = question["pashto"]

        self.correct_answer = correct

        tk.Label(
            self.root,
            text=f"Question {self.question_number + 1}"
                 f" / {len(self.questions)}",
            font=("Arial", 14, "bold"),
            fg="#38BDF8",
            bg="#101827"
        ).pack(pady=20)

        tk.Label(
            self.root,
            text=prompt,
            font=("Arial", 28, "bold"),
            fg="white",
            bg="#101827"
        ).pack(pady=35)

        self.feedback = tk.Label(
            self.root,
            text="Choose the correct translation",
            font=("Arial", 13),
            fg="#CBD5E1",
            bg="#101827"
        )
        self.feedback.pack(pady=10)

        self.answer_buttons = []

        options = question["options"]

        if self.direction.get() == "Urdu to Pashto":
            options = question["options_pashto"]

        for option in options:
            button = tk.Button(
                self.root,
                text=option,
                font=("Arial", 15),
                bg="#263449",
                fg="white",
                width=25,
                command=lambda answer=option:
                    self.check_answer(answer)
            )
            button.pack(pady=7)
            self.answer_buttons.append(button)

        tk.Label(
            self.root,
            text=f"Score: {self.score}",
            font=("Arial", 13, "bold"),
            fg="#22C55E",
            bg="#101827"
        ).pack(pady=20)

    def check_answer(self, answer):
        if answer == self.correct_answer:
            self.score += 10
            self.feedback.config(
                text="Correct! Well done!",
                fg="#22C55E"
            )
        else:
            self.feedback.config(
                text=f"Correct answer: {self.correct_answer}",
                fg="#F87171"
            )

        for button in self.answer_buttons:
            button.config(state="disabled")

        self.root.after(1300, self.next_question)

    def next_question(self):
        self.question_number += 1
        self.show_question()

    def show_result(self):
        self.clear_screen()

        tk.Label(
            self.root,
            text="QUIZ COMPLETED!",
            font=("Arial", 27, "bold"),
            fg="#38BDF8",
            bg="#101827"
        ).pack(pady=70)

        tk.Label(
            self.root,
            text=f"Your final score: {self.score}",
            font=("Arial", 24, "bold"),
            fg="#22C55E",
            bg="#101827"
        ).pack(pady=20)

        tk.Button(
            self.root,
            text="PLAY AGAIN",
            font=("Arial", 15, "bold"),
            bg="#0EA5E9",
            fg="white",
            command=self.show_home
        ).pack(pady=25)

        tk.Button(
            self.root,
            text="EXIT",
            font=("Arial", 13),
            command=self.root.destroy
        ).pack(pady=10)


if __name__ == "__main__":
    window = tk.Tk()
    app = SmartQuiz(window)
    window.mainloop()                                                   
    