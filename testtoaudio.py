from gtts import gTTS
from playsound import playsound

speech = "audio.mp3"

language = 'en'
audioconverter = gTTS(text =input("enter your text") , lang = language , slow =False)
audioconverter.save(speech)
playsound(speech)
print("test to audio is successful")
