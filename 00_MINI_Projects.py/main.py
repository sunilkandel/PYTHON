import speech_recognition as sr
import webbrowser as wb
import pyttsx3 as pt
import Music_library as ml


recognizer = sr.Recognizer()
engine = pt.init()


def speak(text):
    engine.say(text)
    engine.runAndWait()
    
  
  
def  process_command (command):
    # speak (f"you said {order}")
    # print(order)
    if "open google" in command.lower() or "open browser" in command.lower():
        wb.open("https://google.com")
        
    elif "open facebook" in command.lower() or "open fb" in command.lower():
        wb.open("https://facebook.com")
        
    elif  "open youtube" in command.lower() or "open yt" in command.lower():
        wb.open("https://youtube.com")
        
    elif   "open instagram" in command.lower() or "open ig" in command.lower():
        wb.open("https://instagram.com")
        
    elif  "open tiktok" in command.lower() or "open tt" in command.lower():
        wb.open("https://tiktok.com")
        
    elif  "open manga park" in command.lower() or "open manga" in command.lower():
        wb.open("https://mangapark.com")
        
    elif  "open AI" in command.lower() or "open chatgpt" in command.lower():
        wb.open("https://chatgpt.com")

    elif command.lower().startswith("play"):
        song = command.lower().split(" ")[1]
        link = ml.music[song]
        wb.open(link)
        
    elif "exit" in command.lower() or "quit" in command.lower() or "stop" in command.lower():
        speak("Goodbye!")
        print("\nGoodbye.....!")
        exit()
    
    else:
        speak("I'm not sure how to help with that command")

    
    
if __name__ == "__main__":
    speak(f" Initializing  Your Commands....")
    print(f" Initializing  Your Commands....")
    while True:
        r = sr.Recognizer()
        
        try:
            with sr.Microphone() as source:
                print("Listening.........")
                # recognizer.adjust_for_ambient_noise(source, duration=0.5)
                # Longer timeout and phrase time for wake word detection
                audio = r.listen(source)
            
            word = r.recognize_google(audio)
            print("Recognizing.........")
            if "lily" in word.lower():
                speak("yeah..")
                
                with sr.Microphone() as source:
                    print("\nlily listening.........")
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = r.listen(source, timeout=2, phrase_time_limit=1)


                    command = recognizer.recognize_google(audio)
                    process_command(command)
            elif "jarvis" in word.lower():
                speak("yeah..")
                
                with sr.Microphone() as source:
                    print("\njarvis listening.........")
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = r.listen(source)


                    command = recognizer.recognize_google(audio)
                    process_command(command)
                    
            elif "siri" in word.lower():
                speak("yeah..")
                
                with sr.Microphone() as source:
                    print("\nsiri listening.........")
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = r.listen(source)


                    command = recognizer.recognize_google(audio)
                    process_command(command)

            else:
                print(f"{word}\n")
                    
        except Exception as e:
            print(f"Error {e}\n")