import tkinter as tk
from controller import StopwatchTimerController

if __name__ == "__main__":
    root = tk.Tk()
    app = StopwatchTimerController(root)
    root.mainloop()