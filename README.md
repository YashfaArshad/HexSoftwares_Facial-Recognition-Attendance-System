# 📸 Face  Recognition Attendance System 

A real-time Face Detection-based Attendance System built using Python, OpenCV, and Streamlit. This application captures video from a webcam, detects faces, and automatically records attendance with timestamps, eliminating manual effort.

This project demonstrates how computer vision can be applied to automate real-world tasks such as employee or student attendance tracking.

🚀 Features:
- Real-time face detection using webcam  
- Automatic attendance marking with timestamp  
- Interactive web interface using Streamlit  
- CSV-based data storage  
- Fast and lightweight system  

🛠️ Tech Stack:
Python, OpenCV, Streamlit, Pandas  

📂 Project Structure:
face_attendance/  
│── app_streamlit.py  
│── attendance.csv  
│── haarcascade_frontalface_default.xml  

⚙️ Setup & Run:
1. Clone repository  
git clone https://github.com/your-username/face-attendance.git  
cd face-attendance  

2. Install dependencies  
pip install streamlit opencv-python pandas  

3. Run application  
streamlit run app_streamlit.py  

4. Open in browser  
http://localhost:8501  

📸 How It Works:
- User enters their name  
- Clicks "Start Camera"  
- Webcam detects face  
- Attendance is marked automatically  
- Data is saved in attendance.csv  

📊 Output Example:
Name | Time  
John | 14:32:10  

🎯 Use Cases:
Employee attendance, classroom tracking, basic security systems  

⚠️ Limitations:
This project uses face detection (not full face recognition), so it cannot identify multiple users automatically and requires manual name input.  

🔮 Future Improvements:
Add face recognition, multi-user detection, image storage, and cloud deployment  

📌 Learning Outcomes:
Computer vision basics, real-time video processing, and Streamlit web app development  

🎥 Demo Idea:
Show entering name → camera detects face → attendance gets recorded  

🙌 This project was developed as part of an AI Internship task.
