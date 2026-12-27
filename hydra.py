import speech_recognition as sr
import pyttsx3
import random
import playsound
import subprocess
import webb


rowser
import time
import os
import wikipedia
import smtplib

engine=pyttsx3.init('sapi5')
voices=engine.getProperty('voices')
engine.setProperty('voices',voices[0].id)

def wish_me():
    wish_me=time.localtime().tm_hour
    wish_me=int(wish_me)
    # print(wish_me)
    if wish_me>=0 and wish_me<12:
        engine.say('very good morning sir')
        engine.runAndWait()
    elif wish_me>=12 and wish_me<=16:
        engine.say('good afternoon sir')
        engine.runAndWait()
    elif wish_me>16:
        engine.say('good evening sir')
        engine.runAndWait()

wish_me()
time.sleep(1)
# engine.say('sir, i am hydra')
# engine.runAndWait()
engine.say('sir , how may i help you')
engine.runAndWait()

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

xtrue=True
while xtrue==True:
    command=''
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print('please say sir')
        # r.pause_threshold = 0.2
        r.energy_threshold = 400
        audio1=r.record(source,duration=5)
    try:
        command=r.recognize_google(audio1,language='en-in')
        command=command.lower()
        print('user said',command)
        # r.quit()
    except:
        print('hi')
        print(command)
    print(command)
    
    if command.lower()=='who are you':
        speak('sir , i am hydra')
        speak('i am a artificial intelligence')
        speak('i was created on feb 12 , 2020')
    elif command.lower()=="open vs code":
        try:
            engine.say('ok sir , opening vs code')
            engine.runAndWait()
            subprocess.call(r"C:\Users\MEHAR\AppData\Local\Programs\Microsoft VS Code\Code.exe")
        except:
            speak('something went wrong')
    elif command.lower()=='open youtube':
        engine.say('ok sir , opening youtube')
        engine.runAndWait()
        webbrowser.register('chrome',None,webbrowser.BackgroundBrowser("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"))
        webbrowser.get('chrome').open_new('youtube.com')
        command=''
    elif command=='bye hydra'or command=='bye' or command=='sleep':
        engine.say('ok sir , have a nice day')
        engine.runAndWait()
        xtrue=False
        break
    elif command.lower()=='open gmail':
        engine.say('ok sir , opening gmail')
        engine.runAndWait()
        webbrowser.register('chrome',None,webbrowser.BackgroundBrowser('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'))
        webbrowser.get('chrome').open_new_tab('https://mail.google.com/mail/u/1/?tab=wm&ogbl#inbox')
        command=""
    elif command.lower()=='open whatsapp':
        engine.say('ok sir , opening whatsaap')
        engine.runAndWait()
        webbrowser.register('chrome',None,webbrowser.BackgroundBrowser('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'))
        webbrowser.get('chrome').open_new('https://web.whatsapp.com')
        command=""
    elif command=='open anupama':
        engine.say('ok sir , starting anupama show')
        engine.runAndWait()
        webbrowser.register('chrome',None,webbrowser.BackgroundBrowser('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'))
        webbrowser.get('chrome').open_new('https://www.hotstar.com/in/tv/anupama/1260022017')
        command=""
    elif command=='play lyrics':
        my_list_for_shariyian=[r'C:\Users\MEHAR\Desktop\karan shariyian\karan 1.mp3',r'C:\Users\MEHAR\Desktop\karan shariyian\karan 2.mp3',r'C:\Users\MEHAR\Desktop\karan shariyian\karan 3.mp3',r'C:\Users\MEHAR\Desktop\karan shariyian\karan 4.mp3',r'C:\Users\MEHAR\Desktop\karan shariyian\karan 5.mp3']
        try:
            x=random.choice(my_list_for_shariyian)
            engine.say('ok sir, playing it')
            engine.runAndWait()
            playsound.playsound(x)
        except Exception as e:
            speak("I could not find the music files sir.")
        command=''
    elif command=='play it again':
        engine.say('ok sir, playing it again')
        engine.runAndWait()
        my_list_for_shariyian=[r'C:\Users\MEHAR\Desktop\karan shariyian\karan 1.mp3',r'C:\Users\MEHAR\Desktop\karan shariyian\karan 2.mp3',r'C:\Users\MEHAR\Desktop\karan shariyian\karan 3.mp3',r'C:\Users\MEHAR\Desktop\karan shariyian\karan 4.mp3',r'C:\Users\MEHAR\Desktop\karan shariyian\karan 5.mp3']
        try:
            x=random.choice(my_list_for_shariyian)
            playsound.playsound(x)
        except:
            speak("I could not find the music files sir.")
        command=''
    elif 'wikipedia' in command.lower():
        speak('ok sir, searching from wikipedia')
        command=command.replace('wikipedia','')
        try:
            x=wikipedia.summary(command,sentences=2)
            speak(x)
            command=''
        except:
            speak('sir no result found')
            command=''
        command=''
    elif command=='open hotstar':
        speak('ok sir opening hotstar')
        webbrowser.register('chrome',None,webbrowser.BackgroundBrowser("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"))
        webbrowser.get('chrome').open_new('hotstar.com')
    elif command=='open google':
        speak('ok sir opening google')
        webbrowser.register('chrome',None,webbrowser.BackgroundBrowser("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"))
        webbrowser.get('chrome').open_new('google.com')
    elif command=='start recording':
        speak('ok sir , recording started')
        try:
            x=sr.Recognizer()
            r=sr.Recognizer()
            with sr.Microphone() as source:
                # r.pause_threshold = 0.2
                r.energy_threshold = 400
                audio1=r.record(source,duration=10)
                voice=r.recognize_google(audio1,language='en-in')
                voice=voice.lower()
                speak(voice)
        except:
            speak('something went wrong')
            voice=voice.lower()
        voice=voice.lower()
        command=''
    elif command=="good hydra" or command=="very good hydra":
        speak('thankyou sir')
    elif command=='how are you':
        speak('i am great sir')
    elif command=='what do you mean':
         speak('i do you mean if neemrath kalani will not study then i will call to pasha and if neemrath kalani will write 2 page of english then i will bring a toy for him and if will not write  2 page then i will cal to hehehheehhhhee')
    elif command=='hare krishna':
        speak('hare krishna sir , have a nice day')
