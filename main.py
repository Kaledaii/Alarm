from playsound import playsound
import time
import os

def alarm(seconds):
    time_elapsed=0
    
    while time_elapsed < seconds:
        os.system('cls')
        time_left=seconds-time_elapsed
        minutes_left=time_left//60
        seconds_left=time_left%60
        print('Alarm⏰')
        print(f'{minutes_left:02d}:{seconds_left:02d}',end='\r')
        time.sleep(1)
        time_elapsed+=1
    else:
        print('00:00')
        playsound('alarm.mp3')
minutes=int(input("How many minutes to wait: "))
seconds=int(input("How many seconds to wait: "))
timer=(minutes*60)+seconds
alarm(timer)