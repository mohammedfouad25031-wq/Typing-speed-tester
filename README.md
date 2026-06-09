# Typing Speed & Accuracy Tester 🚀

A desktop application built with Python and Tkinter designed to measure your typing speed (in seconds and Words Per Minute) and calculate your accuracy percentage based on a custom text input.

---

## 📌 Features

* **Custom Text Input:** Users can enter any sentence or paragraph they want to practice on.
* **WPM Calculation:** Computes Words Per Minute (WPM) dynamically based on the exact duration of the test.
* **Accuracy Checker:** Monitors your typed characters and compares them with the original text to calculate the exact accuracy percentage.
* **Interactive GUI:** Built using Tkinter with seamless transitions (text entry, start, dynamic display, and results).
* **Instant Results:** Displays the elapsed time, speed, and accuracy in a clean popup box upon completion.

---

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **GUI Library:** Tkinter (Python's built-in GUI package)
* **Time Tracking:** `time` module

---

## 🚀 How It Works

1. **Setup:** Enter the sentence you want to test yourself against and click **"Start Test"**.
2. **Typing:** The application locks in the text, displays it clearly, opens a typing field, and starts the timer.
3. **Calculation:** Once you finish typing and click **"Finish"**, the app analyzes:
   * **Time:** Total duration in seconds ($time = end\_time - start\_time$).
   * **Speed:** Words Per Minute ($WPM = (\text{words} / \text{duration}) \times 60$).
   * **Accuracy:** Compares your characters matching the original string positionally.
4. **Output:** A popup alert appears showing your final stats.

---

## 💻 Installation & Usage

### Prerequisites
Make sure you have Python installed on your system. Tkinter comes pre-installed with standard Python installations.

### Running the Project
1. Clone the repository:
   ```bash
   git clone [https://github.com/mohammedfouad25031-wq/typing-speed-tester.git](https://github.com/mohammedfouad25031-wq/typing-speed-tester.git)
