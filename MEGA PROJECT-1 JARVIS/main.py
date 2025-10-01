import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "5164df77b0364cfcb94e5778999cd28a"

def speak(text):
    engine.say(text)
    engine.runAndWait()
    
def processcommand(c):
   if "open google" in c.lower():
       webbrowser.open("https://google.com")  
   
   elif "open youtube" in c.lower():
       webbrowser.open("https://youtube.com")
   
   elif "open facebook" in c.lower():
       webbrowser.open("https://facebook.com")
       
   elif "open linkedin" in c.lower():
       webbrowser.open("https://linkedin.com")   
       
   elif "open instagram" in c.lower():
       webbrowser.open("https://instagram.com")    
       
   elif c.lower().startswith("play"):
       song= c.lower().split(" ")[1]
       link = musiclibrary.music[song]
       webbrowser.open(link)
       
   elif "news" in c.lower():
       r= requests.get("https://newsapi.org/v2/top-headlines?country=us&category=business&apiKey=5164df77b0364cfcb94e5778999cd28a")
       data = r.json()
       titles = [article["title"] for article in data["articles"]]
       speak(titles)
       
   
if __name__ == "__main__":
    speak("initializing Jarvis....")
    while True:
        #setting up wake word as "Jarvis"
        #obtaining audio from the microphone
        r = sr.Recognizer()
       
        print("Recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout = 2, phrase_time_limit = 1)
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                speak("Yaa")
                #Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    
                    processcommand(command)
           
        except Exception as e:
            print("error ; {0}".format(e))        
            