import pygame
import time
from datetime import datetime, timedelta

CLEAR = "\033[02j"
CLEAR_AND_RETURN = "\033[H"


def alarm(seconds):

    wakeup_time = datetime.now() + timedelta(seconds=seconds)
    print(f"⏰ Alarm set for {wakeup_time.strftime('%H:%M:%S')}\n")

    time_elapsed = 0
    print(CLEAR)

    while time_elapsed < seconds:
        time.sleep(1)
        time_elapsed += 1

        time_left = seconds - time_elapsed
        minutes_left = time_left // 60
        seconds_left = time_left % 60

        print(
            f"{CLEAR_AND_RETURN}Alarm will sound in: {minutes_left:02d}:{seconds_left:02d}")

    pygame.mixer.init()
    pygame.mixer.music.load("alarm_slow.mp3")
    pygame.mixer.music.play()

    print("Wake up! ⏰⏰⏰")

    while pygame.mixer.music.get_busy():
        time.sleep(1)


if __name__ == "__main__":
    minutes = int(input("Enter many minutes to wait: "))
    seconds = int(input("Enter many seconds to wait: "))
    total_seconds = minutes * 60 + seconds
    alarm(total_seconds)
