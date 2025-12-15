#Python Alarm clock

import time
import datetime
import pygame


def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}")
    sound_file = "my_music.mp3"
    is_running = True
    
    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)
        time.sleep(1)
    
        if current_time == alarm_time:
            print("Wake up, lil bro😪")
            is_running = False

            
            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()
            
            while pygame.mixer.music.get_busy():
                print("Ringing..............................")
                time.sleep(1)   #it will wait after the alarm rings.


if __name__ == "__main__":
    alarm_time = input("Enter an alarm time (HH:MM:SS): ")
    set_alarm(alarm_time)
    
            