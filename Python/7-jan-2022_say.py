import pyttsx3

engine = pyttsx3.init()
this = input("waht the fuck is this?:")
engine.say(this)
engine.runAndWait()
