import pyttsx3
from pydub import AudioSegment, effects
from random import randint

promt = input("Enter the promt : ")

engine = pyttsx3.init()
engine.setProperty('rate', 110)
engine.setProperty('volume', 0.7)
engine.save_to_file(promt, f'audio_{randint(3,100)}.wav')
engine.runAndWait()

