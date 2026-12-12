import os
import random
import time

from prometheus_client import (
    Counter,
    Gauge,
    Histogram,
    start_http_server,
)

EVENTS_TOTAL = Counter(
    "lab_events_total",
    "Общее количество сгенерированных событий",
)

TEMPERATURE = Gauge(
    "lab_temperature_celsius",
    "Смоделированная температура в градусах Цельсия",
)

LOAD_PERCENT = Gauge(
    "lab_load_percent",
    "Смоделированная загрузка в процентах",
)

OPERATION_DURATION = Histogram(
    "lab_operation_duration_seconds",
    "Продолжительность выполнения смоделированной операции",
    buckets=(0.01, 0.025, 0.05, 0.1, 0.2, 0.3, 0.5),
)

# Параметры генерации метрик (самостоятельное задание, раздел 10).
# Базовый вариант из методички: загрузка 5–95 %, операции 0.01–0.3 с.
# Изменённый вариант задаётся переменной окружения LAB_MODE=high_load:
# загрузка 60–100 %, операции 0.1–0.5 с (имитация перегрузки).
MODE = os.getenv("LAB_MODE", "normal")

if MODE == "high_load":
    LOAD_RANGE = (60.0, 100.0)
    DURATION_RANGE = (0.1, 0.5)
else:
    LOAD_RANGE = (5.0, 95.0)
    DURATION_RANGE = (0.01, 0.3)


def main():
    # HTTP-сервер предоставляет метрики на порту 8000.
    start_http_server(8000)
    print(f"Metrics server started on :8000, mode={MODE}")

    temperature = 22.0

    while True:
        operation_started = time.monotonic()

        # Имитация выполнения полезной работы.
        time.sleep(random.uniform(*DURATION_RANGE))

        operation_duration = time.monotonic() - operation_started
        OPERATION_DURATION.observe(operation_duration)
        EVENTS_TOTAL.inc()

        # Случайное изменение температуры в заданных пределах.
        temperature += random.uniform(-0.5, 0.5)
        temperature = max(18.0, min(30.0, temperature))
        TEMPERATURE.set(temperature)

        LOAD_PERCENT.set(random.uniform(*LOAD_RANGE))

        time.sleep(1)


if __name__ == "__main__":
    main()
