import time
import threading
import pyautogui
from keyboard import wait


def click_thread():
    """Функция потока, выполняющая клики."""
    global running
    while running:
        # Имитация щелчка левой кнопкой мыши
        pyautogui.click(button='left')
        # Пауза перед следующим кликом
        time.sleep(click_delay / 1000)


# Глобальные переменные
running = False
click_count = None
click_delay = None


def main():
    global running, click_count, click_delay

    print("Автокликер")
    try:
        # Получение количества кликов и интервала
        click_count = int(input("Введите количество кликов (-1 для бесконечного режима): "))
        click_delay = float(input("Введите интервал между кликами (мс): "))

        # Преобразуем миллисекунды в секунды
        click_delay /= 1000

        # Запуск основного цикла кликов
        running = True
        thread = threading.Thread(target=click_thread)
        thread.start()

        # Ждем остановки нажатия Esc
        wait('esc')
        running = False
        print("\nАвтоклик остановлен.")

    except ValueError:
        print("Ошибка ввода. Попробуйте снова.")


if __name__ == "__main__":
    main()