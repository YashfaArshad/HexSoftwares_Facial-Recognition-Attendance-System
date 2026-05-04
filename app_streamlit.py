# app_streamlit.py

import streamlit as st
import cv2
import pandas as pd
from datetime import datetime

# Load face detector
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

st.title("📸 Face Attendance System")

name = st.text_input("Enter Your Name")

run = st.button("Start Camera")

if run:
    cap = cv2.VideoCapture(0)

    stframe = st.empty()
    marked = False

    try:
        df = pd.read_csv("attendance.csv")
    except:
        df = pd.DataFrame(columns=["Name", "Time"])

    while True:
        ret, frame = cap.read()
        if not ret:
            st.error("Camera not working")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x,y), (x+w,y+h), (255,0,0), 2)

            if not marked and name != "":
                time_now = datetime.now().strftime("%H:%M:%S")
                df.loc[len(df)] = [name, time_now]
                df.to_csv("attendance.csv", index=False)
                st.success(f"✅ Attendance marked for {name}")
                marked = True

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        stframe.image(frame)

        if marked:
            break

    cap.release()