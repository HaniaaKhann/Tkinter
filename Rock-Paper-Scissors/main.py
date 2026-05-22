import random as r
import tkinter as tk
from tkinter import ttk, messagebox

choices =["rock", "paper", "scissors"]
tie =["Great minds think alike. Unfortunately.", "We are equally predictable.", "Suspicious… are you reading my code?"]
comp_win =["Skill issue detected.", "Human intelligence remains under review", "I calculated your defeat 0.3 seconds ago." ]
comp_lose=["Impossible…", "I demand a rematch.", "You win this round, organic being." ]


class MyGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Rock, Paper, Scissors")
        self.root.geometry("700x500")
        self.root.configure(bg="#AF4C3C")

        self.match_count = 0
        self. user_win = 0
        self.computer_win = 0

        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.style.configure("Custom.TButton", background="#AF4C3C",bordercolor="white", borderwidth=2,foreground="white", focusthickness=0, font=("Segoe UI", 14, "bold"), padding=12)
        self.style.map("Custom.TButton", background=[("active", "#D95B4C")])
        self.style.configure("TLabel",background="#AF4C3C", foreground="white", font=("Segoe UI", 16, "bold"), justify="center")

        self.label = ttk.Label(self.root, text=" 🎮 Choose your move!", anchor="center")
        self.label.pack(pady=30)

        # MAIN BUTTON CONTAINER
        self.main_button_frame = ttk.Frame(self.root)
        self.main_button_frame.pack(pady=25)

        # ROCK FRAME
        self.rock_frame = ttk.Frame(self.main_button_frame)
        self.rock_frame.pack(side="left", padx=0)

        self.rock_button = ttk.Button(
            self.rock_frame,
            style="Custom.TButton",
            text="Rock",
            width =12,
            command=lambda: self.play_game(0)
        )
        self.rock_button.pack()

        # PAPER FRAME
        self.paper_frame = ttk.Frame(self.main_button_frame)
        self.paper_frame.pack(side="left", padx=0)

        self.paper_button = ttk.Button(
            self.paper_frame,
            style="Custom.TButton",
            text="Paper",
            width =12,
            command=lambda: self.play_game(1)
        )
        self.paper_button.pack()

        # SCISSORS FRAME
        self.scissors_frame = ttk.Frame(self.main_button_frame)
        self.scissors_frame.pack(side="left", padx=0)

        self.scissors_button = ttk.Button(
            self.scissors_frame,
            style="Custom.TButton",
            text="Scissors",
            width =12,
            command=lambda: self.play_game(2)
        )
        self.scissors_button.pack()

        #RESET BUTTON
        self.reset_button = ttk.Button(self.root, style = "Custom.TButton", text="Play Again", command=self.reset_game)
        self.reset_button.pack(pady=5)
        self.reset_button.pack_forget()

        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()

    def play_game(self, user_input):
            if self.match_count == 3:
                return
            choose_number = r.randint(0,2)
            round_number = self.match_count + 1
            if choose_number == user_input:
                result = ("It's a tie! " + r.choice(tie))
            elif (choose_number == 0 and user_input == 2) or (choose_number == 1 and user_input == 0) or (choose_number == 2 and user_input == 1):
                self.computer_win += 1
                result = ("I win! " + r.choice(comp_win))
            else:
                self.user_win += 1
                result = ("You win! " + r.choice(comp_lose))
            self.match_count += 1

            self.label.config(
                text=f"🎯 Round {round_number}/3\n\n"
                f"Computer chose {choices[choose_number]}.\n\n"
                f"{result}\n\n"
                f"Score: Computer {self.computer_win} - User {self.user_win}"
            )
            if self.match_count == 3:
                if self.user_win > self.computer_win:
                    messagebox.showinfo("Game Over", "You won the match!")
                elif self.computer_win > self.user_win:
                    messagebox.showinfo("Game Over", "You lost the match! What about a rematch?")
                else:
                    messagebox.showinfo("Game Over", "The match is a tie!")
                self.rock_button.config(state="disabled")
                self.paper_button.config(state="disabled")
                self.scissors_button.config(state="disabled")

                self.reset_button.pack()


    def reset_game(self):
        self.match_count = 0
        self.user_win = 0
        self.computer_win = 0
        self.label.config(text="Choose your move!")
        self.rock_button.config(state="normal")
        self.paper_button.config(state="normal")
        self.scissors_button.config(state="normal")

        self.reset_button.pack_forget()

    def on_closing(self):
            if messagebox.askokcancel("Quit", "Do you want to quit?"):
                self.root.destroy()
        
MyGUI()
