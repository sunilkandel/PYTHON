import speech_recognition as sr
import webbrowser as wb
import pyttsx3 as pt
import time

# Initialize recognizer and text-to-speech engine
recognizer = sr.Recognizer()
engine = pt.init()
engine.setProperty('rate', 150)  # Adjust speaking rate

def speak(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def process_command(order):
    print(f"Command received: {order}")
    order_lower = order.lower()
    
    # Website commands with proper condition checking
    if "open google" in order_lower:
        speak("Opening Google")
        wb.open("https://google.com")
        
    elif "open facebook" in order_lower:
        speak("Opening Facebook")
        wb.open("https://facebook.com")
        
    elif "open youtube" in order_lower:
        speak("Opening YouTube")
        wb.open("https://youtube.com")
        
    elif "open instagram" in order_lower or "open insta" in order_lower:
        speak("Opening Instagram")
        wb.open("https://instagram.com")
        
    elif "open tiktok" in order_lower:
        speak("Opening TikTok")
        wb.open("https://tiktok.com")
        
    elif "open mangapark" in order_lower:
        speak("Opening MangaPark")
        wb.open("https://mangapark.com")
    
    elif "exit" in order_lower or "quit" in order_lower or "stop" in order_lower:
        speak("Goodbye!")
        exit()
    
    else:
        speak("I'm not sure how to help with that command")

if __name__ == "__main__":
    speak("Hello, Initializing your voice assistant")
    
    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                # Adjust for ambient noise
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                # Longer timeout and phrase time for wake word detection
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)
            
            try:
                command = recognizer.recognize_google(audio)
                if "jarvis" in command.lower():
                    speak("Yes, I'm listening")
                    
                    with sr.Microphone() as source:
                        print("Waiting for command...")
                        recognizer.adjust_for_ambient_noise(source, duration=0.5)
                        # Longer timeout and phrase time for actual commands
                        audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                        
                    try:
                        order = recognizer.recognize_google(audio)
                        process_command(order)
                    except sr.UnknownValueError:
                        speak("Sorry, I didn't catch that command")
                    except sr.RequestError:
                        speak("Sorry, my speech service is down")
            
            except sr.UnknownValueError:
                # No need to speak when wake word isn't detected
                pass
            except sr.RequestError:
                speak("Sorry, my speech service is down")
                
        except KeyboardInterrupt:
            speak("Goodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")
            # Only speak error if it's not just background noise
            if str(e) != "listening timed out":
                speak("An error occurred")
            time.sleep(1)
