import json

class StopwatchTimerModel:
    """Модель: хранит состояние секундомера, таймера и список результатов."""
    def __init__(self):
        self.stopwatch_time = 0.0
        self.stopwatch_running = False
        self.stopwatch_paused = False

        self.timer_time = 0.0
        self.timer_running = False
        self.timer_paused = False

        self.results = []
        self.update_callback = None

    def set_update_callback(self, callback):
        self.update_callback = callback

    def notify_view(self):
        if self.update_callback:
            self.update_callback()

    # --- Секундомер ---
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

    # --- Таймер ---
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

    # --- Результаты ---
    def add_result(self, text):
        self.results.append(text)
        self.notify_view()

    def clear_results(self):
        self.results.clear()
        self.notify_view()

    def set_results(self, results_list):
        self.results = results_list.copy()
        self.notify_view()

    # --- Форматирование времени ---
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