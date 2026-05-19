import tkinter as tk
from tkinter import ttk, messagebox, Menu, filedialog

class StopwatchTimerView:
    """Представление: строит GUI, отображает модель, передаёт действия в контроллер."""
    def __init__(self, root, controller):
        self.root = root
        self.controller = controller
        self.root.title("Секундомер и таймер")
        self.root.geometry("500x500")
        self.root.resizable(True, True)

        style = ttk.Style()
        style.theme_use('clam')

        # Переменные для полей ввода таймера
        self.timer_minutes_var = tk.StringVar(value="0")
        self.timer_seconds_var = tk.StringVar(value="5")

        self.create_menu()
        self.create_notebook()
        self.create_stopwatch_tab()
        self.create_timer_tab()
        self.create_results_tab()

    def create_menu(self):
        menubar = Menu(self.root)
        self.root.config(menu=menubar)

        file_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Файл", menu=file_menu)
        file_menu.add_command(label="Сохранить результаты", command=self.controller.save_results)
        file_menu.add_command(label="Загрузить результаты", command=self.controller.load_results)
        file_menu.add_separator()
        file_menu.add_command(label="Очистить результаты", command=self.controller.clear_results)
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.root.quit)

        help_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Справка", menu=help_menu)
        help_menu.add_command(label="О программе", command=self.show_about)

    def create_notebook(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.stopwatch_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.stopwatch_frame, text="Секундомер")

        self.timer_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.timer_frame, text="Таймер")

        self.results_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.results_frame, text="Результаты")

    def create_stopwatch_tab(self):
        self.stopwatch_label = ttk.Label(self.stopwatch_frame, text="00:00:00", font=("Arial", 48))
        self.stopwatch_label.pack(pady=20)

        btn_frame = ttk.Frame(self.stopwatch_frame)
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text="Старт", command=self.controller.start_stopwatch).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Пауза", command=self.controller.pause_stopwatch).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Сброс", command=self.controller.reset_stopwatch).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Записать результат", command=self.controller.record_stopwatch_result).pack(side=tk.LEFT, padx=5)

    def create_timer_tab(self):
        input_frame = ttk.Frame(self.timer_frame)
        input_frame.pack(pady=20)
        ttk.Label(input_frame, text="Минуты:").grid(row=0, column=0, padx=5)
        self.timer_minutes_spin = tk.Spinbox(input_frame, from_=0, to=99, width=5, textvariable=self.timer_minutes_var)
        self.timer_minutes_spin.grid(row=0, column=1, padx=5)
        ttk.Label(input_frame, text="Секунды:").grid(row=0, column=2, padx=5)
        self.timer_seconds_spin = tk.Spinbox(input_frame, from_=0, to=59, width=5, textvariable=self.timer_seconds_var)
        self.timer_seconds_spin.grid(row=0, column=3, padx=5)
        ttk.Button(input_frame, text="Установить", command=self.controller.set_timer_from_entry).grid(row=0, column=4, padx=10)

        self.timer_label = ttk.Label(self.timer_frame, text="00:00:00", font=("Arial", 48))
        self.timer_label.pack(pady=20)

        btn_frame = ttk.Frame(self.timer_frame)
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text="Старт таймера", command=self.controller.start_timer).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Пауза таймера", command=self.controller.pause_timer).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Сброс таймера", command=self.controller.reset_timer).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Записать результат", command=self.controller.record_timer_result).pack(side=tk.LEFT, padx=5)

    def create_results_tab(self):
        self.results_listbox = tk.Listbox(self.results_frame, height=15)
        self.results_listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        scrollbar = ttk.Scrollbar(self.results_listbox, orient=tk.VERTICAL, command=self.results_listbox.yview)
        self.results_listbox.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def update_stopwatch_display(self, time_str):
        self.stopwatch_label.config(text=time_str)

    def update_timer_display(self, time_str):
        self.timer_label.config(text=time_str)

    def update_results_display(self, results):
        self.results_listbox.delete(0, tk.END)
        for res in results:
            self.results_listbox.insert(tk.END, res)

    def show_about(self):
        messagebox.showinfo("О программе", "Секундомер и таймер\nВариант 7\nКроссплатформенное приложение на tkinter")