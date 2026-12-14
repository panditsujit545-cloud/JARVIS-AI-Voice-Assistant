import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import musicLibrary
# import requests

# pip install pocketsphinx

recognizer = sr.Recognizer()
# newsapo= "d093053d72bc40248998159804e067d"

# Modified speak function
def speak(text):
    print("Jarvis speaking:", text)
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    del engine

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
        speak("opening google")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
        speak("Opening facebook")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
        speak("Opening linkedin")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
        speak("Opening youtube")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
        speak(f"playing {song}")
    

if __name__ == "__main__":
    speak("Initializing Jarvis...")

    while True:
        r = sr.Recognizer()
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(
                    source,
                    timeout=2,
                    phrase_time_limit=1
                )

            word = r.recognize_google(audio)
            print("Recognized:", word)

            if "jarvis" in word.lower():
                speak("Ya")

                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis active...")
                    audio = r.listen(
                        source,
                        timeout=2,
                        phrase_time_limit=1
                    )

                    command = r.recognize_google(audio)
                    print(command)

                    processCommand(command)

        except Exception as e:
            print("Error:", e)
