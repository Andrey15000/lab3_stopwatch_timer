import json
from tkinter import filedialog, messagebox
from model import StopwatchTimerModel
from view import StopwatchTimerView

class StopwatchTimerController:
    def __init__(self, root):
        self.model = StopwatchTimerModel()
        self.view = StopwatchTimerView(root, self)
        self.model.set_update_callback(self.update_view)

        self.stopwatch_after_id = None
        self.timer_after_id = None

        self.schedule_stopwatch_updates()
        self.schedule_timer_updates()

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

    # --- Секундомер ---
    def start_stopwatch(self):
        self.model.start_stopwatch()

    def pause_stopwatch(self):
        self.model.pause_stopwatch()

    def reset_stopwatch(self):
        self.model.reset_stopwatch()

    def record_stopwatch_result(self):
        current = self.model.get_stopwatch_str()
        self.model.add_result(f"[Секундомер] {current}")

    # --- Таймер ---
    def set_timer_from_entry(self):
        try:
            minutes = int(self.view.timer_minutes_var.get())
            seconds = int(self.view.timer_seconds_var.get())
            total = minutes * 60 + seconds
            self.model.set_timer(total)
            self.model.reset_timer()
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

    # --- Работа с JSON ---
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