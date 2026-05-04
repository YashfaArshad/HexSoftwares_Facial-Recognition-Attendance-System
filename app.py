# app.py

import cv2
import pandas as pd
from datetime import datetime

# Load face detector
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# Load attendance file
try:
    df = pd.read_csv("attendance.csv")
except:
    df = pd.DataFrame(columns=["Name", "Time"])

name = input("Enter your name: ")

cap = cv2.VideoCapture(0)

marked = False  # prevent duplicate entry

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x,y), (x+w,y+h), (255,0,0), 2)

        if not marked:
            time_now = datetime.now().strftime("%H:%M:%S")
            df.loc[len(df)] = [name, time_now]
            df.to_csv("attendance.csv", index=False)
            print("✅ Attendance Marked")
            marked = True

    cv2.imshow("Face Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # press ESC to exit
        break

cap.release()
cv2.destroyAllWindows()