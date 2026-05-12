import json
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkinter import Menu

# ---------------------- МОДЕЛЬ ----------------------
class StopwatchTimerModel:
    """Хранит состояние секундомера, таймера и список записей."""
    def __init__(self):
        # Секундомер: время в секундах (с плавающей точкой)
        self.stopwatch_time = 0.0
        self.stopwatch_running = False
        self.stopwatch_paused = False

        # Таймер: оставшееся время в секундах
        self.timer_time = 0.0
        self.timer_running = False
        self.timer_paused = False

        # Список результатов (список строк)
        self.results = []

        # Callback для обновления GUI
        self.update_callback = None

    def set_update_callback(self, callback):
        self.update_callback = callback

    def notify_view(self):
        if self.update_callback:
            self.update_callback()

    # ---------- Секундомер ----------
    def start_stopwatch(self):
        if not self.stopwatch_running:
            self.stopwatch_running = True
            self.stopwatch_paused = False
            self.notify_view()

    def pause_stopwatch(self):
        if self.stopwatch_running and not self.stopwatch_paused:
            self.stopwatch_paused = True
            self.stopwatch_running = False
            self.notify_view()

    def reset_stopwatch(self):
        self.stopwatch_time = 0.0
        self.stopwatch_running = False
        self.stopwatch_paused = False
        self.notify_view()

    def tick_stopwatch(self, delta=0.01):
        if self.stopwatch_running and not self.stopwatch_paused:
            self.stopwatch_time += delta
            self.notify_view()

    # ---------- Таймер ----------
    def set_timer(self, seconds):
        self.timer_time = max(0.0, seconds)

    def start_timer(self):
        if self.timer_time > 0 and not self.timer_running:
            self.timer_running = True
            self.timer_paused = False
            self.notify_view()

    def pause_timer(self):
        if self.timer_running and not self.timer_paused:
            self.timer_running = False
            self.timer_paused = True
            self.notify_view()

    def reset_timer(self):
        self.timer_running = False
        self.timer_paused = False
        self.notify_view()

    def tick_timer(self, delta=0.01):
        if self.timer_running and not self.timer_paused:
            if self.timer_time > 0:
                self.timer_time = max(0.0, self.timer_time - delta)
                self.notify_view()
                if self.timer_time == 0.0:
                    self.timer_running = False
                    self.timer_paused = False
                    self.add_result("Таймер завершил отсчёт!")
                    self.notify_view()
            return self.timer_time == 0.0
        return False

    # ---------- Результаты ----------
    def add_result(self, text):
        self.results.append(text)
        self.notify_view()

    def clear_results(self):
        self.results.clear()
        self.notify_view()

    def set_results(self, results_list):
        self.results = results_list.copy()
        self.notify_view()

    # ---------- Форматирование ----------
    def get_stopwatch_str(self):
        minutes = int(self.stopwatch_time // 60)
        seconds = int(self.stopwatch_time % 60)
        hundredths = int((self.stopwatch_time % 1) * 100)
        return f"{minutes:02d}:{seconds:02d}:{hundredths:02d}"

    def get_timer_str(self):
        minutes = int(self.timer_time // 60)
        seconds = int(self.timer_time % 60)
        hundredths = int((self.timer_time % 1) * 100)
        return f"{minutes:02d}:{seconds:02d}:{hundredths:02d}"


# ---------------------- ПРЕДСТАВЛЕНИЕ ----------------------
class StopwatchTimerView:
    """Строит GUI и отображает модель."""
    def __init__(self, root, controller):
        self.root = root
        self.controller = controller
        self.root.title("Секундомер и таймер")
        self.root.geometry("500x500")
        self.root.resizable(True, True)

        # Стиль
        style = ttk.Style()
        style.theme_use('clam')

        # Переменные для виджетов (объявлены ДО создания вкладок)
        self.timer_minutes_var = tk.StringVar(value="0")
        self.timer_seconds_var = tk.StringVar(value="5")   # для примера 5 секунд

        # Создание меню
        self.create_menu()

        # Основной контейнер с вкладками
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Вкладка секундомера
        self.stopwatch_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.stopwatch_frame, text="Секундомер")
        self.create_stopwatch_tab()

        # Вкладка таймера
        self.timer_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.timer_frame, text="Таймер")
        self.create_timer_tab()

        # Вкладка результатов
        self.results_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.results_frame, text="Результаты")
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

    def create_stopwatch_tab(self):
        # Отображение времени
        self.stopwatch_label = ttk.Label(self.stopwatch_frame, text="00:00:00", font=("Arial", 48))
        self.stopwatch_label.pack(pady=20)

        # Кнопки
        btn_frame = ttk.Frame(self.stopwatch_frame)
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text="Старт", command=self.controller.start_stopwatch).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Пауза", command=self.controller.pause_stopwatch).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Сброс", command=self.controller.reset_stopwatch).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Записать результат", command=self.controller.record_stopwatch_result).pack(side=tk.LEFT, padx=5)

    def create_timer_tab(self):
        # Поле ввода времени (используем обычный tk.Spinbox, т.к. ttk.Spinbox есть не везде)
        input_frame = ttk.Frame(self.timer_frame)
        input_frame.pack(pady=20)
        ttk.Label(input_frame, text="Минуты:").grid(row=0, column=0, padx=5)
        self.timer_minutes_spin = tk.Spinbox(input_frame, from_=0, to=99, width=5, textvariable=self.timer_minutes_var)
        self.timer_minutes_spin.grid(row=0, column=1, padx=5)
        ttk.Label(input_frame, text="Секунды:").grid(row=0, column=2, padx=5)
        self.timer_seconds_spin = tk.Spinbox(input_frame, from_=0, to=59, width=5, textvariable=self.timer_seconds_var)
        self.timer_seconds_spin.grid(row=0, column=3, padx=5)

        ttk.Button(input_frame, text="Установить", command=self.controller.set_timer_from_entry).grid(row=0, column=4, padx=10)

        # Отображение оставшегося времени
        self.timer_label = ttk.Label(self.timer_frame, text="00:00:00", font=("Arial", 48))
        self.timer_label.pack(pady=20)

        # Кнопки управления таймером
        btn_frame = ttk.Frame(self.timer_frame)
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text="Старт таймера", command=self.controller.start_timer).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Пауза таймера", command=self.controller.pause_timer).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Сброс таймера", command=self.controller.reset_timer).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Записать результат", command=self.controller.record_timer_result).pack(side=tk.LEFT, padx=5)

    def create_results_tab(self):
        # Listbox для отображения результатов
        self.results_listbox = tk.Listbox(self.results_frame, height=15)
        self.results_listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        scrollbar = ttk.Scrollbar(self.results_listbox, orient=tk.VERTICAL, command=self.results_listbox.yview)
        self.results_listbox.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def update_results_display(self, results):
        self.results_listbox.delete(0, tk.END)
        for res in results:
            self.results_listbox.insert(tk.END, res)

    def update_stopwatch_display(self, time_str):
        self.stopwatch_label.config(text=time_str)

    def update_timer_display(self, time_str):
        self.timer_label.config(text=time_str)

    def show_about(self):
        messagebox.showinfo("О программе", "Секундомер и таймер\nВариант 7\nКроссплатформенное приложение на tkinter")


# ---------------------- КОНТРОЛЛЕР ----------------------
class StopwatchTimerController:
    def __init__(self, root):
        self.model = StopwatchTimerModel()
        self.view = StopwatchTimerView(root, self)
        self.model.set_update_callback(self.update_view)

        # ID для планировщика
        self.stopwatch_after_id = None
        self.timer_after_id = None

        # Запуск циклов обновления
        self.schedule_stopwatch_updates()
        self.schedule_timer_updates()

    # ---------- Обновление интерфейса ----------
    def update_view(self):
        self.view.update_stopwatch_display(self.model.get_stopwatch_str())
        self.view.update_timer_display(self.model.get_timer_str())
        self.view.update_results_display(self.model.results)

    def schedule_stopwatch_updates(self):
        self.model.tick_stopwatch(delta=0.01)
        self.stopwatch_after_id = self.view.root.after(10, self.schedule_stopwatch_updates)

    def schedule_timer_updates(self):
        self.model.tick_timer(delta=0.01)
        self.timer_after_id = self.view.root.after(10, self.schedule_timer_updates)

    # ---------- Секундомер ----------
    def start_stopwatch(self):
        self.model.start_stopwatch()

    def pause_stopwatch(self):
        self.model.pause_stopwatch()

    def reset_stopwatch(self):
        self.model.reset_stopwatch()

    def record_stopwatch_result(self):
        current = self.model.get_stopwatch_str()
        self.model.add_result(f"[Секундомер] {current}")

    # ---------- Таймер ----------
    def set_timer_from_entry(self):
        try:
            minutes = int(self.view.timer_minutes_var.get())
            seconds = int(self.view.timer_seconds_var.get())
            total = minutes * 60 + seconds
            self.model.set_timer(total)
            self.model.reset_timer()  # останавливаем, если шёл
            self.update_view()
        except ValueError:
            messagebox.showerror("Ошибка", "Введите целые числа для минут и секунд")

    def start_timer(self):
        if self.model.timer_time > 0:
            self.model.start_timer()
        else:
            messagebox.showwarning("Таймер", "Установите время таймера")

    def pause_timer(self):
        self.model.pause_timer()

    def reset_timer(self):
        self.model.reset_timer()

    def record_timer_result(self):
        current = self.model.get_timer_str()
        self.model.add_result(f"[Таймер] {current}")

    def clear_results(self):
        if messagebox.askyesno("Очистка", "Удалить все записи результатов?"):
            self.model.clear_results()

    # ---------- Работа с JSON ----------
    def save_results(self):
        filename = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON files", "*.json")])
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(self.model.results, f, ensure_ascii=False, indent=2)
                messagebox.showinfo("Сохранение", f"Результаты сохранены в {filename}")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось сохранить: {e}")

    def load_results(self):
        filename = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                if isinstance(data, list):
                    self.model.set_results(data)
                    messagebox.showinfo("Загрузка", f"Загружено {len(data)} записей")
                else:
                    messagebox.showerror("Ошибка", "Неверный формат файла")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось загрузить: {e}")


# ---------------------- ЗАПУСК ----------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = StopwatchTimerController(root)
    root.mainloop()