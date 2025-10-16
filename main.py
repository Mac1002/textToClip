import pyttsx3
import tkinter as tk
from tkinter import filedialog
import os
import datetime

__version__ = "1.0"

print(f"textToClip Version {__version__}")

def main():
    engine = pyttsx3.init()
    
    # List of voices 
    # 0= david 1= zira 
    voices = engine.getProperty("voices")
    for i, voice in enumerate(voices):
        print(f"{i}: {voice.name}")

    # Chooses the voice with validation
    while True:
        try:
            choice = int(input("Enter the number of the voice you want: "))
            if 0 <= choice < len(voices):
                engine.setProperty("voice", voices[choice].id)
                break
            else:
                print("invalid choice.")
        except ValueError:
            print("Enter a valid number.")

    # Sets the speed
    while True:
        try:
            rate = int(input("Enter speech rate (100=slow, 200=normal, 300=fast): ")) # i like 100-200
            engine.setProperty("rate", rate)
            break
        except ValueError:
            print("Enter a valid number.")

    # gets the text
    entered_text = input("Your Text (or type 'q' to quit): ").strip().lower()    
    if entered_text.lower() in ("q"):
        print("Goodbye")
        return
        
    #chooses the directory folder
    print(f"Please choose a directory to save the file")
    save_path = filedialog.askdirectory()
    if not save_path:
        print("No path selected. Exiting.")
        return
    
    # saves the file
    filename = f"ttc_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"
    full_path = os.path.join(save_path, filename)
    engine.save_to_file(entered_text, full_path)
    engine.runAndWait()

    print(f"File saved to {full_path}")

if __name__ == "__main__":
    main()
