import tkinter as tk
from tkinter import messagebox
import math
import time
import random

class FakeCoinGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Fake Coin Detection Game!")
        self.root.geometry("1400x900")
        self.root.configure(bg="#465235")

#variables

        self.genuine_weight = 10
        self.num_coins = 12
        self.coins = []
        self.fake_index = -1
        self.fake_type = "lighter"
        self.selected = []
        self.weighings = 0
        self.game_running = False

        self.dc_start = 0
        self.dc_end = 0
#timer
        self.start_time = 0
        self.elapsed_time = 0
        self.timer_running = False

#guess
        self.guess_mode = False
#title
        title = tk.Label(
            root,
            text="🪙 Fake Coin Detection Game 🪙",
            font=("Times New Roman", 28, "bold"),
            fg="#FFFFFF",
            bg="#465235"
        )
        title.pack(pady=5)
#top waala frame
        top = tk.Frame(root, bg="#465235")
        top.pack(pady=5)

        tk.Label(
            top,
            text="Enter Coins (1-50):",
            font=("Times New Roman", 12, "bold"),
            bg="#f4f4f4"
        ).grid(row=0, column=0)

        self.coin_entry = tk.Entry(top, width=10)
        self.coin_entry.insert(0, "12")
        self.coin_entry.grid(row=0, column=1, padx=10)
# me buttons
        tk.Button(
            top,
            text="Start Game",
            bg="#66cc66",
            fg="black",
            font=("Times New Roman", 11, "bold"),
            command=self.start_game
        ).grid(row=0, column=2, padx=8)

        tk.Button(
            top,
            text="Weigh Selected",
            bg="#66b3ff",
            fg="black",
            font=("Times New Roman", 11, "bold"),
            command=self.weigh_selected
        ).grid(row=0, column=3, padx=8)

        tk.Button(
            top,
            text="Guess Fake",
            bg="#ffcc66",
            fg="black",
            font=("Times New Roman", 11, "bold"),
            command=self.enable_guess_mode
        ).grid(row=0, column=4, padx=8)

        tk.Button(
            top,
            text="Auto BF",
            bg="#99ff99",
            fg="black",
            font=("Times New Roman", 11, "bold"),
            command=self.auto_solve_bf
        ).grid(row=0, column=5, padx=8)

        tk.Button(
            top,
            text="Auto D&C",
            bg="#99ddff",
            fg="black",
            font=("Times New Roman", 11, "bold"),
            command=self.auto_solve_dc
        ).grid(row=0, column=6, padx=8)

        tk.Button(
            top,
            text="Reset 🔄",
            bg="#ff7777",
            fg="black",
            font=("Times New Roman", 11, "bold"),
            command=self.reset_game
        ).grid(row=0, column=7, padx=8)

#labels
        self.info = tk.Label(
            root,
            text="Start the game to begin",
            font=("Times New Roman", 15, "bold"),
            fg="#222",
            bg="#f4f4f4"
        )

        self.info.pack(pady=4)

        self.stats = tk.Label(
            root,
            text="Moves: 0",
            font=("Times New Roman", 13, "bold"),
            fg="#006600",
            bg="#f4f4f4"
        )

        self.stats.pack()
        self.timer_label = tk.Label(
            root,
            text="Time: 0.0 sec",
            font=("Times New Roman", 13, "bold"),
            fg="#cc6600",
            bg="#f4f4f4"
        )

        self.timer_label.pack(pady=2) 

        main_frame = tk.Frame(root, bg="#f4f4f4")
        main_frame.pack()
        self.canvas = tk.Canvas(
            main_frame,
            width=1000,
            height=650,
            bg="white",
            highlightthickness=0
        )

        self.canvas.grid(row=0, column=0, padx=6)
#right side panel
        side = tk.Frame(main_frame, bg="#213020", width=340, height=650) #dark green right pe
        side.grid(row=0, column=1, sticky="ns")
        side.grid_propagate(False)

        tk.Label(
            side,
            text="User Log",
            font=("Times New Roman", 16, "bold"),
            bg="#FFFFFF"
        ).pack(pady=5)

        self.log_box = tk.Text(
            side,
            width=50,
            height=25,
            font=("Consolas", 11),
            bg="white"
        )

        self.log_box.pack(padx=10, pady=5)
        self.draw_scale()

    def log(self, message):

        self.log_box.insert(tk.END, message + "\n\n")
        self.log_box.see(tk.END)

    def draw_scale(self):

        # selected coins box
        self.canvas.create_rectangle(
            80, 450,
            360, 530,
            fill="#A8D7B0",
            outline="black",
            width=3
        )

        self.canvas.create_text(
            220,
            430,
            text="Selected Coins",
            font=("Times New Roman", 13, "bold")
        )

        self.selected_display = self.canvas.create_text(
            220,
            490,
            text="None",
            width=250,
            font=("Times New Roman", 12, "bold")
        )

        # Eexpected weight ka dbba
        self.canvas.create_rectangle(
            650, 450,
            930, 530,
            fill="#dbffa6",
            outline="black",
            width=3
        )

        self.canvas.create_text(
            790,
            430,
            text="Expected Weight",
            font=("Times New Roman", 13, "bold")
        )

        self.expected_display = self.canvas.create_text(
            790,
            490,
            text="0.00 g",
            font=("Times New Roman", 14, "bold")
        )
        self.canvas.create_rectangle( #box above spring
            450, 60,
            550, 90,
            fill="#444"
        )

        self.spring = self.canvas.create_line( # spring line
            500, 90,
            500, 220,
            width=6,
            fill="gray"
        )

        self.hook = self.canvas.create_oval( #hook
            485, 220,
            515, 250,
            outline="black",
            width=3
        )

        self.platform = self.canvas.create_rectangle( #platform
            420, 250,
            580, 290,
            fill="#999",
            outline="black",
            width=3
        )
        self.canvas.create_rectangle(        # digi weigher box
            420, 330,
            580, 410,
            fill="black",
            outline="#00aa00",
            width=3
        )

        self.scale_display = self.canvas.create_text(
            500,
            370,
            text="0.00 g",
            fill="#00ff66",
            font=("Courier", 24, "bold")
        )

        # mode n instr circle

        self.mode_circle = self.canvas.create_oval(
            760, 40,
            960, 230,
            fill="#d1f5c4",
            outline="#213020",
            width=3
        )

        self.mode_text = self.canvas.create_text(
            860,
            135,
            text="Start Game",
            width=160,
            font=("Times New Roman", 12, "bold")
        )

#gaaaaaaaaaamestartaptaptapt

    def start_game(self):
        try:
            self.num_coins = int(self.coin_entry.get())
        except:

            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid integer from 1-50"
            )
            return

        if self.num_coins < 1 or self.num_coins > 50:

            messagebox.showerror(
                "Invalid Range",
                "Please enter number of coins between 1 and 50"
            )

            return

        self.canvas.delete("coin")

        self.coins = [self.genuine_weight] * self.num_coins
        self.fake_index = random.randint(0, self.num_coins - 1)
        self.fake_type = random.choice([
            "lighter",
            "heavier"
        ])

        if self.fake_type == "lighter":

            self.coins[self.fake_index] = (
                self.genuine_weight - 2
            )

        else:

            self.coins[self.fake_index] = (
                self.genuine_weight + 2
            )

        self.selected = []
        self.weighings = 0
        self.game_running = True
        self.guess_mode = False
        self.dc_start = 0
        self.dc_end = self.num_coins - 1

        # timer

        self.start_time = time.time()
        self.timer_running = True
        self.update_timer()
        self.draw_coins()
        self.update_stats()
        self.update_selected_display()
        self.log_box.delete(1.0, tk.END)
        self.log(
            f"Game started with {self.num_coins} coins"
        )

        self.info.config(
            text="Select any coins and weigh them"
        )

        self.canvas.itemconfig(
            self.mode_text,
            text=
            "This is your scale!\n\n"
            "Select coins & click\n"
            "   Weigh Selected"
        )

    def draw_coins(self):
        self.coin_shapes = []
        cols = math.ceil(math.sqrt(self.num_coins))
        size = 50
        gap = 15

        for i in range(self.num_coins):
            row = i // cols
            col = i % cols

            x1 = 40 + col * (size + gap)
            y1 = 40 + row * (size + gap)

            x2 = x1 + size
            y2 = y1 + size

            coin = self.canvas.create_oval(
                x1,
                y1,
                x2,
                y2,
                fill="#e3a814",
                outline="#e0960b",
                width=3,
                tags=("coin", f"coin{i}")
            )

            self.canvas.tag_bind(
                coin,
                "<Button-1>",
                lambda e, idx=i:
                self.select_coin(idx)
            )

            self.canvas.create_text(
                x1 + size/2,
                y1 + size/2,
                text=str(i + 1),
                fill="white",
                font=("Times New Roman", 10, "bold"),
                tags="coin"
            )

            self.coin_shapes.append(coin)

    def update_timer(self):

        if self.timer_running:

            self.elapsed_time = (
                time.time() - self.start_time
            )

            self.timer_label.config(
                text=f"Time: {self.elapsed_time:.1f} sec"
            )

            self.root.after(100, self.update_timer)

    def select_coin(self, index):

        if not self.game_running:
            return

        if self.guess_mode:

            self.guess_fake(index)
            return

        if index in self.selected:

            self.selected.remove(index)

            self.canvas.itemconfig(
                self.coin_shapes[index],
                fill="#d4af37"
            )

        else:

            self.selected.append(index)

            self.canvas.itemconfig(
                self.coin_shapes[index],
                fill="#ff9933"
            )

        self.update_selected_display()

    def update_selected_display(self):

        if not self.selected:
            display = "None"
        else:
            display = ", ".join(
                str(i + 1)
                for i in self.selected
            )

        self.canvas.itemconfig(
            self.selected_display,
            text=display
        )

        expected = (
            len(self.selected)
            * self.genuine_weight
        )

        self.canvas.itemconfig(
            self.expected_display,
            text=f"{expected:.2f} g"
        )

    def weigh_selected(self):

        if not self.selected:
            return
        total = 0
        for i in self.selected:
            total += self.coins[i]
        self.weighings += 1
        self.animate_scale(total)

        expected = (
            len(self.selected)
            * self.genuine_weight
        )

        if total == expected:
            result = "ALL SELECTED COINS APPEAR GENUINE"

        elif total > expected:
            result = "A HEAVIER FAKE COIN MAY BE SELECTED"

        else:
            result = "A LIGHTER FAKE COIN MAY BE SELECTED"

        self.info.config(
            text=result
        )

        self.log(
            f"Weighing #{self.weighings}\n"
            f"Selected Coins: {display_list(self.selected)}\n"
            f"Expected Weight: {expected} g\n"
            f"Measured Weight: {total} g\n"
            f"Result: {result}"
        )

        self.update_stats()

 #spring stretch
 
    def animate_scale(self, value):

        stretch = 220 + (value * 1.5)

        self.canvas.coords(
            self.spring,
            500, 90,
            500, stretch
        )

        self.canvas.coords(
            self.hook,
            485, stretch,
            515, stretch + 30
        )

        self.canvas.coords(
            self.platform,
            420, stretch + 30,
            580, stretch + 70
        )

        flashes = 6

        def flash(i):
            if i <= 0:
                self.canvas.itemconfig(
                    self.scale_display,
                    text=f"{value:.2f} g",
                    fill="#00ff66"
                )

                return

            color = (
                "#00ff66"
                if i % 2 == 0
                else "white"
            )

            self.canvas.itemconfig(
                self.scale_display,
                fill=color
            )

            self.root.after(
                120,
                lambda: flash(i - 1)
            )

        flash(flashes)

    def enable_guess_mode(self):

        self.guess_mode = True

        self.canvas.itemconfig(
            self.mode_text,
            text=
            "PICK\n"
            "THE\n"
            "FAKE\n"
            "COIN"
        )

        self.info.config(
            text="Click a coin to guess the fake"
        )

    def guess_fake(self, guess):

        self.guess_mode = False

        if guess == self.fake_index:

            self.reveal_fake(guess)

        else:

            messagebox.showerror(
                "Wrong Guess",
                f"Coin #{guess+1} is genuine!"
            )

    def reveal_fake(self, index):

        self.timer_running = False

        self.canvas.itemconfig(
            self.coin_shapes[index],
            fill="#ff3333"
        )

        optimal_dc = math.ceil(
            math.log2(self.num_coins)
        )

        optimal_bf = self.num_coins

        messagebox.showinfo(
            "Fake Coin Found",
            f"🎉 Fake Coin: #{index+1}\n"
            f"Type: {self.fake_type.upper()}\n\n"
            f"Your Moves: {self.weighings}\n"
            f"Time: {self.elapsed_time:.1f} sec\n\n"
            f"Brute Force Worst Case: {optimal_bf}\n"
            f"Divide & Conquer: {optimal_dc}"
        )

        self.info.config(
            text=f" Fake coin found: #{index+1}"
        )

        self.log(
            f"FAKE FOUND → Coin #{index+1}\n"
            f"Type: {self.fake_type.upper()}"
        )

        self.game_running = False

    def update_stats(self):

        dc_optimal = math.ceil(
            math.log2(self.num_coins) 
        )

        bf_optimal = self.num_coins - 1

        self.stats.config(
            text=
            f"Your Moves: {self.weighings}     "
            f"BF Worst Case: {bf_optimal}     "
            f"D&C: {dc_optimal}"
        )

    def auto_solve_bf(self):

        if not self.game_running:
            return

        self.log(
            "Starting Brute Force Auto Solve"
        )

        def check(index):

            if index >= self.num_coins:
                return

            for i in range(self.num_coins):

                self.canvas.itemconfig(
                    self.coin_shapes[i],
                    fill="#d4af37"
                )

            self.selected = [index]

            self.canvas.itemconfig(
                self.coin_shapes[index],
                fill="#ff9933"
            )

            self.update_selected_display()

            self.log(
                f"Checking Coin #{index+1}"
            )

            self.weigh_selected()

            if self.coins[index] != self.genuine_weight:

                self.reveal_fake(index)

                return

            self.root.after(
                1400,
                lambda: check(index + 1)
            )

        check(0)

    def auto_solve_dc(self):

        if not self.game_running:
            return

        self.dc_start = 0
        self.dc_end = self.num_coins - 1

        self.log(
            "Starting Divide & Conquer Auto Solve"
        )

        def solve():

            if not self.game_running:
                return

            start = self.dc_start
            end = self.dc_end

            if start == end:

                self.reveal_fake(start)

                return

            mid = (start + end) // 2

            self.selected = list(
                range(start, mid + 1)
            )

            for i in range(self.num_coins):

                self.canvas.itemconfig(
                    self.coin_shapes[i],
                    fill="#d4af37"
                )

            for i in self.selected:

                self.canvas.itemconfig(
                    self.coin_shapes[i],
                    fill="#ff9933"
                )

            self.update_selected_display()

            expected = (
                len(self.selected)
                * self.genuine_weight
            )

            total = sum(
                self.coins[i]
                for i in self.selected
            )

            self.weigh_selected()

            self.log(
                f"Dividing Range {start+1}-{end+1}\n"
                f"Checking Left Half {start+1}-{mid+1}"
            )

            if total == expected:

                self.dc_start = mid + 1

                self.log(
                    "Left half genuine → moving right"
                )

            else:

                self.dc_end = mid

                self.log(
                    "Weight mismatch → fake in left half"
                )

            self.root.after(1800, solve)

        solve()

#reset
    def reset_game(self):

        self.canvas.delete("coin")
        self.selected.clear()
        self.weighings = 0
        self.game_running = False
        self.timer_running = False
        self.guess_mode = False
        self.timer_label.config(
            text="Time: 0.0 sec"
        )
        self.canvas.itemconfig(
            self.scale_display,
            text="0.00 g"
        )
        self.canvas.itemconfig(
            self.expected_display,
            text="0.00 g"
        )
        self.canvas.itemconfig(
            self.selected_display,
            text="None"
        )
        self.info.config(
            text="Game Reset"
        )
        self.log_box.delete(1.0, tk.END)
        self.update_stats()
#helper
def display_list(lst):

    return ", ".join(
        str(i + 1)
        for i in lst
    )

#run app
root = tk.Tk()
game = FakeCoinGame(root)
root.mainloop()

