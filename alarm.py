import datetime
import time
import winsound  # Works on Windows

def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time} 🕒")

    while True:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")

        if current_time == alarm_time:
            print("⏰ Wake up! Alarm ringing!")
            for _ in range(10):
                winsound.Beep(1000, 500)
            break

        time.sleep(1)


print("=== Alarm Clock ===")
alarm_time = input("Enter alarm time (HH:MM:SS): ")

set_alarm(alarm_time)
