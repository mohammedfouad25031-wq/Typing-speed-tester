import time
import tkinter as tk
from tkinter import messagebox

class TypingMaster:
    def __init__(self):
        
        self.window = tk.Tk()
        self.window.title("Typing Speed Test")
        self.window.geometry("600x350")

        self.start_time = 0

        tk.Label(self.window, text="Typing Speed Test", font=("Arial", 20, "bold")).pack(pady=10)
        tk.Label(self.window, text="Enter a sentence:", font=("Arial", 12)).pack()
        
        self.text_entry = tk.Entry(self.window, width=50, font=("Arial", 12))
        self.text_entry.pack(pady=5)

        tk.Button(self.window , text="Start Test", command=self.start_test).pack(pady=10)

        self.display_text = tk.Label(self.window, font=("Arial", 14), wraplength=550)
        self.display_text.pack(pady=5)

        self.user_entry = tk.Entry(self.window, width=50, font=("Arial", 12))
        self.finish_button = tk.Button(self.window, text="Finish", command=self.calculate_results)

        self.window.mainloop()

    def start_test(self):
        self.original_text = self.text_entry.get()
        
        if not self.original_text:
            messagebox.showerror("Error", "Please enter a sentence!")
            return

        self.display_text.config(text=f"Type This:\n{self.original_text}")
        self.user_entry.pack(pady=5)
        self.finish_button.pack(pady=10)
        
        self.start_time = time.time() 

    def calculate_results(self):
        duration = time.time() - self.start_time 
        user_input = self.user_entry.get()

        if duration == 0: 
            duration = 0.1 # Prevent division by zero error if the button is clicked extremely fast


        words = len(self.original_text.split())
        wpm = (words / duration) * 60

        correct_chars = 0
        for char1, char2 in zip(user_input, self.original_text):
            if char1 == char2:
                correct_chars += 1
        
        if len(self.original_text) > 0:
            accuracy = (correct_chars / len(self.original_text)) * 100
        else:
            accuracy = 0

        result = f"Time: {duration:.2f} seconds\nSpeed: {wpm:.2f} WPM\nAccuracy: {accuracy:.2f}%"
        messagebox.showinfo("Result", result)

if __name__ == "__main__":
    TypingMaster()
