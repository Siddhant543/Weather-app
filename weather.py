from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import http.client
import requests
import os
from dotenv import load_dotenv
import json

# Load the API key from the .env file
def config():
    load_dotenv()
    api_key = os.getenv("api_key")
    return api_key

# Check for internet connection is called in getdata()
def checkInternet(host="1.1.1.1", timeout=8):
    conn = http.client.HTTPConnection(host, timeout=timeout)
    try:
        conn.request("HEAD", "/")
        return True
    except Exception:
        return False
    finally:
        conn.close()

# Get weather data for the selected city
def getData():
    if not checkInternet():
        root =Tk()
        root.withdraw()
        messagebox.showwarning("Connection Error", "No internet connection detected. Please check your network settings.")
        root.destroy()
    
    city=cityName.get()
    data=requests.get("https://api.openweathermap.org/data/2.5/weather?q="+city+"&appid="+config()).json()
    
    if data["cod"]=="401":
        root =Tk()
        root.withdraw()
        messagebox.showerror("API Key Error", "Invalid API key. Please read the requirements.")
        root.destroy()
    
    climate1.config(text=data["weather"][0]["main"])
    hum1.config(text=str(int(data["main"]["humidity"]))+"%")
    temp1.config(text=str(int(data["main"]["temp"]-273.15))+"°C")
    pressure1.config(text=str(int(data["main"]["pressure"]))+"mb")

# Create the main window
win=Tk()
win.title("Weather")
win.config(bg ="sky blue")
win.geometry("500x640")
win.resizable(False,False)

name=Label(win,text="Weather App",font=("Time New Roman",40,"bold"))
name.place(x=25,y=50,height=50,width=450)

cityName=StringVar()

# Load the states and cities from the JSON file
with open("india_states_cities.json") as file:
    states_cities = json.load(file)
keys=list(states_cities.keys())
state=ttk.Combobox(win,values=keys,font=("Time New Roman",20),state="readonly")
state.set("Select a state")

# Update the cities combobox based on the selected state
def update_cities(event):
    select_state = state.get()
    cities = states_cities.get(select_state, [])
    city.config(values=cities)
    city.set("Select a city")
state.bind("<<ComboboxSelected>>", update_cities)

city=ttk.Combobox(win,values=[],font=("Time New Roman",20),state="readonly",textvariable=cityName)
city.set("Select a city")

state.place(x=25,y=120,height=50,width=450)
city.place(x=25,y=190,height=50,width=450)

done=Button(win,text="Done",font=("Time New Roman",20,"bold"),command=getData)
done.place(x=200,y=260,height=50,width=100)

climate=Label(win,text="Climate",font=("Time New Roman",10,"bold"))
climate.place(x=25,y=330,height=50,width=210)
climate1=Label(win,text="",font=("Time New Roman",10,"bold"))
climate1.place(x=250,y=330,height=50,width=210)

hum=Label(win,text="Humidity",font=("Time New Roman",10,"bold"))
hum.place(x=25,y=400,height=50,width=210)
hum1=Label(win,text="",font=("Time New Roman",10,"bold"))
hum1.place(x=250,y=400,height=50,width=210)

temp=Label(win,text="Temperature",font=("Time New Roman",10,"bold"))
temp.place(x=25,y=470,height=50,width=210)
temp1=Label(win,text="",font=("Time New Roman",10,"bold"))
temp1.place(x=250,y=470,height=50,width=210)

pressure=Label(win,text="Pressure",font=("Time New Roman",10,"bold"))
pressure.place(x=25,y=540,height=50,width=210)
pressure1=Label(win,text="",font=("Time New Roman",10,"bold"))
pressure1.place(x=250,y=540,height=50,width=210)



win.mainloop()