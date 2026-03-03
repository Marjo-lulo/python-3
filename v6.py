import time
import datetime
import pygame

def set(al):
    print(f"Alarm set for {al}")
    sd = "ma.mp3"
    is_r = True
    while is_r:
        cr = datetime.datetime.now().strftime("%H:%M:%S")
        print(cr)
        if cr == al:
            print("WAKE UP! 🔔")
            pygame.mixer.init()
            pygame.mixer.music.load(sd)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                time.sleep(1)
            is_r = False
        time.sleep(1)

if __name__ == "__main__":
    al = input("Enter the alarm time (HH:MM:SS): ")
    set(al)