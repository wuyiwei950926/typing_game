<<<<<<< HEAD
import tkinter as tk
import random

WORD_BANKS = {
    "Normal": ["apple", "banana", "keyboard", "cherry", "window"],
    "Hard": ["binary search", "linked list", "cloud storage"],
    "Nightmare": [
        "Practice makes perfect.",
        "Accuracy is more important than speed."
    ]
}

class TypingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Speed Typing Challenge")
        self.root.geometry("800x500")
        self.root.config(bg="#0f2942")

        self.rounds = 0
        self.current_round = 0
        self.score = 0
        self.time_left = 0
        self.difficulty = None
        self.current_word = ""
        self.timer_job = None

        title = tk.Label(
            root,
            text="Speed Typing Challenge",
            font=("Times New Roman", 22, "bold"),
            fg="white",
            bg="#0f2942"
        )
        title.pack(pady=20)

        round_frame = tk.Frame(root, bg="#0f2942")
        round_frame.pack()

        tk.Label(
            round_frame,
            text="Rounds:",
            font=("Arial", 14),
            fg="white",
            bg="#0f2942"
        ).pack(side="left", padx=5)

        self.round_entry = tk.Entry(round_frame, width=5, font=("Arial", 14))
        self.round_entry.pack(side="left")

        diff_frame = tk.Frame(root, bg="#0f2942")
        diff_frame.pack(pady=10)

        self.normal_btn = tk.Button(
            diff_frame,
            text="Normal",
            width=10,
            command=lambda: self.set_difficulty("Normal")
        )
        self.normal_btn.pack(side="left", padx=5)

        self.hard_btn = tk.Button(
            diff_frame,
            text="Hard",
            width=10,
            command=lambda: self.set_difficulty("Hard")
        )
        self.hard_btn.pack(side="left", padx=5)

        self.nm_btn = tk.Button(
            diff_frame,
            text="Nightmare",
            width=10,
            command=lambda: self.set_difficulty("Nightmare")
        )
        self.nm_btn.pack(side="left", padx=5)

        self.start_btn = tk.Button(
            root,
            text="Start Game",
            width=15,
            height=2,
            command=self.start_game,
            state="disabled"
        )
        self.start_btn.pack(pady=10)

        self.word_label = tk.Label(
            root,
            text="",
            font=("Arial", 26, "bold"),
            fg="lime",
            bg="#0f2942"
        )
        self.word_label.pack(pady=20)

        self.timer_label = tk.Label(
            root,
            text="Time: 0.0s",
            font=("Arial", 16),
            fg="white",
            bg="#0f2942"
        )
        self.timer_label.pack()

        self.input_entry = tk.Entry(root, font=("Arial", 20), width=20)
        self.input_entry.pack(pady=15)

        self.input_entry.bind("<Return>", self.check_answer)

    def set_difficulty(self, diff):
        self.difficulty = diff
        self.start_btn.config(state="normal")

        self.normal_btn.config(bg="white")
        self.hard_btn.config(bg="white")
        self.nm_btn.config(bg="white")

        if diff == "Normal":
            self.normal_btn.config(bg="lightgreen")
        elif diff == "Hard":
            self.hard_btn.config(bg="lightgreen")
        else:
            self.nm_btn.config(bg="lightgreen")

    def start_game(self):
        try:
            self.rounds = int(self.round_entry.get())
        except:
            self.rounds = 5

        self.current_round = 0
        self.score = 0

        if self.timer_job:
            try:
                self.root.after_cancel(self.timer_job)
            except:
                pass

        self.timer_job = None
        self.next_round()

    def next_round(self):
        if self.timer_job:
            try:
                self.root.after_cancel(self.timer_job)
            except:
                pass

        self.timer_job = None

        if self.current_round >= self.rounds:
            self.end_game()
            return

        self.current_round += 1

        self.input_entry.config(state="normal")

        self.current_word = random.choice(WORD_BANKS[self.difficulty])
        self.word_label.config(text=self.current_word, fg="lime")

        self.time_left = 10 if self.difficulty != "Nightmare" else 15

        self.update_timer()

        self.input_entry.delete(0, tk.END)
        self.input_entry.focus()

    def update_timer(self):
        if self.timer_job:
            try:
                self.root.after_cancel(self.timer_job)
            except:
                pass

        self.timer_job = None

        if self.time_left <= 0:
            self.timer_label.config(text="Time: 0.0s")
            self.input_entry.config(state="disabled")

            self.word_label.config(
                text=f"Time's up!\nCorrect: {self.current_word}",
                fg="red"
            )

            self.timer_job = self.root.after(1500, self.next_round)
            return

        self.timer_label.config(text=f"Time: {self.time_left:.1f}s")

        self.time_left -= 0.1

        self.timer_job = self.root.after(100, self.update_timer)

    def check_answer(self, event):
        if self.timer_job:
            try:
                self.root.after_cancel(self.timer_job)
            except:
                pass

        self.timer_job = None

        self.input_entry.config(state="disabled")

        if self.input_entry.get().strip() == self.current_word:
            self.score += 1
            self.word_label.config(text="Correct!", fg="lime")
        else:
            self.word_label.config(
                text=f"Wrong!\nCorrect: {self.current_word}",
                fg="red"
            )

        self.timer_job = self.root.after(800, self.next_round)

    def end_game(self):
        if self.timer_job:
            try:
                self.root.after_cancel(self.timer_job)
            except:
                pass

        self.timer_job = None

        self.word_label.config(
            text=f"Game Over!\nScore: {self.score}/{self.rounds}",
            fg="yellow"
        )


root = tk.Tk()
TypingGame(root)
root.mainloop()
=======
def main():
    print("Hello from 1114-pyhw!")


if __name__ == "__main__":
    main()
>>>>>>> 809c8255cd982800db3351e69b4cfb168f9688a6
