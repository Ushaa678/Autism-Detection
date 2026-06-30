import numpy as np
from flask import Flask, request, jsonify, render_template
import joblib
import sqlite3

import numpy as np
import pandas as pd
from sklearn import metrics 
import warnings
import pickle
import pandas as pd
import numpy as np
import pickle
import sqlite3
import random

import smtplib 
from email.message import EmailMessage
from datetime import datetime

warnings.filterwarnings('ignore')



app = Flask(__name__)

df = pd.read_csv("doctors_data.csv")
doctors1 = df.iloc[0:12].to_dict('records')
doctors2 = df.iloc[12:24].to_dict('records')
doctors3 = df.iloc[24:36].to_dict('records')
doctors4 = df.iloc[36:45].to_dict('records')
@app.route('/')
def index():
    return render_template('index.html')

# @app.route("/about1")
# def about():
#     return render_template("about.html")

# @app.route("/about2")
# def about1():
#     return render_template("about1.html")

# @app.route("/about3")
# def about2():
#     return render_template("about2.html")

# @app.route("/about4")
# def about3():
#     return render_template("about3.html")

@app.route('/logon')
def logon():
	return render_template('signup.html')

@app.route('/login')
def login():
	return render_template('signin.html')

@app.route("/signup")
def signup():
    global otp, username, name, email, number, password
    username = request.args.get('user','')
    name = request.args.get('name','')
    email = request.args.get('email','')
    number = request.args.get('mobile','')
    password = request.args.get('password','')
    con = sqlite3.connect('signup.db')
    cur = con.cursor()
    cur.execute("insert into `info` (`user`,`email`, `password`,`mobile`,`name`) VALUES (?, ?, ?, ?, ?)",(username,email,password,number,name))
    con.commit()
    con.close()
    return render_template("signin.html")
    



@app.route("/signin")
def signin():

    mail1 = request.args.get('user','')
    password1 = request.args.get('password','')
    con = sqlite3.connect('signup.db')
    cur = con.cursor()
    cur.execute("select `user`, `password` from info where `user` = ? AND `password` = ?",(mail1,password1,))
    data = cur.fetchone()

    if data == None:
        return render_template("signin.html")    

    elif mail1 == str(data[0]) and password1 == str(data[1]):
        return render_template("home.html")
    else:
        return render_template("signin.html")



@app.route('/predict',methods=['POST'])
def predict():
    int_features= [float(x) for x in request.form.values()]
    print(int_features,len(int_features))
    final4=[np.array(int_features)]
    model = joblib.load('Model/model_Adolescent_norm.sav')
    predict = model.predict(final4)

    if predict==0:
        output='NO!,You have no ASD based on the input provide!'
    elif predict==1:
        output='YES!,You have ASD, based on the input provide!'

    return render_template('prediction.html', output=output,doctors=doctors1)


@app.route('/predict1',methods=['POST'])
def predict1():
    int_features= [float(x) for x in request.form.values()]
    print(int_features,len(int_features))
    final4=[np.array(int_features)]
    model = joblib.load('Model/model_adults_mas.sav')
    predict = model.predict(final4)

    if predict==0:
        output='NO!,!You have no ASD based on the input provide!'
    elif predict==1:
        output='YES!,You have ASD, based on the input provide!'

    return render_template('prediction.html', output=output,doctors=doctors2)


@app.route('/predict2',methods=['POST'])
def predict2():
    int_features= [float(x) for x in request.form.values()]
    print(int_features,len(int_features))
    final4=[np.array(int_features)]
    model = joblib.load('Model/model_child_mas.sav')
    predict = model.predict(final4)

    if predict==0:
        output='NO!,You have no ASD based on the input provide!'
    elif predict==1:
        output='YES!,You have ASD, based on the input provide!'

    return render_template('prediction.html', output=output,doctors=doctors3)


@app.route('/predict3',methods=['POST'])
def predict3():
    int_features= [float(x) for x in request.form.values()]
    print(int_features,len(int_features))
    final4=[np.array(int_features)]
    model = joblib.load('Model/model_toddler_mas.sav')
    predict = model.predict(final4)

    if predict==0:
        output='NO!,You have no ASD based on the input provide!'
    elif predict==1:
        output='YES!,You have ASD, based on the input provide!'

    return render_template('prediction.html', output=output,doctors=doctors4)


@app.route('/home1')
def home1():
	return render_template('home1.html')


@app.route('/home2')
def home2():
	return render_template('home2.html')


@app.route('/home3')
def home3():
	return render_template('home3.html')


@app.route('/home')
def home():
	return render_template('home.html')


# @app.route('/notebook1')
# def notebook1():
# 	return render_template('Adolescent.html')


# @app.route('/notebook2')
# def notebook2():
# 	return render_template('Adults-Screening.html')


# @app.route('/notebook3')
# def notebook3():
# 	return render_template('Childern.html')


# @app.route('/notebook4')
# def notebook4():
# 	return render_template('Toddler.html')


if __name__ == "__main__":
    app.run(debug=True)




# import os
# import time
# import sqlite3
# import warnings
# from collections import deque

# import cv2
# import mediapipe as mp
# import numpy as np
# import joblib
# from flask import Flask, request, render_template

# warnings.filterwarnings('ignore')

# app = Flask(__name__)

# # ==============================
# # CONFIG
# # ==============================
# UPLOAD_FOLDER = "uploads"
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# # ==============================
# # LOAD DOCTORS DATA
# # ==============================
# import pandas as pd

# df = pd.read_csv("doctors_data.csv")
# doctors1 = df.iloc[0:12].to_dict('records')
# doctors2 = df.iloc[12:24].to_dict('records')
# doctors3 = df.iloc[24:36].to_dict('records')
# doctors4 = df.iloc[36:48].to_dict('records')

# # ==============================
# # MEDIAPIPE SETUP
# # ==============================
# mp_hands = mp.solutions.hands
# mp_face_mesh = mp.solutions.face_mesh
# mp_drawing = mp.solutions.drawing_utils

# MOVEMENT_THRESHOLD = 0.18
# movement_threshold = 5

# # ==============================
# # VIDEO ANALYSIS FUNCTIONS
# # ==============================

# def calculate_movement(curr_landmarks, previous_landmarks):
#     if previous_landmarks is None:
#         return 0
#     return np.linalg.norm(curr_landmarks - previous_landmarks, axis=1).mean()


# def calculate_autism_ratio(static_frame_cntr, total_frame_cntr):
#     if total_frame_cntr > 0:
#         return (static_frame_cntr / total_frame_cntr) * 100
#     return 0


# def calculate_autism_probability(movement_counter, time_elapsed, last_autism_probability):
#     movement_rate = movement_counter / max(time_elapsed, 1e-5)
#     new_autism_probability = movement_rate * 15
#     autism_probability = last_autism_probability * 0.9 + new_autism_probability * 0.1
#     return min(autism_probability, 70.0)


# def analyze_video(video_path):
#     cap = cv2.VideoCapture(video_path)

#     if not cap.isOpened():
#         return {"error": "Cannot open video"}

#     static_frame_count = 0
#     total_frame_count = 0
#     prev_landmarks = None
#     movement_counter = 0
#     last_nose_position = None
#     last_autism_probability = 0

#     face_mesh = mp_face_mesh.FaceMesh(static_image_mode=False, max_num_faces=1, refine_landmarks=True)

#     with mp_hands.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5) as hands:
#         start_time = time.time()

#         while True:
#             success, frame = cap.read()
#             if not success:
#                 break

#             total_frame_count += 1
#             frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

#             # -------- HAND ANALYSIS --------
#             results_hands = hands.process(frame_rgb)
#             if results_hands.multi_hand_landmarks:
#                 for hand_landmarks in results_hands.multi_hand_landmarks:
#                     current_landmarks = np.array([(lm.x, lm.y, lm.z) for lm in hand_landmarks.landmark])
#                     movement = calculate_movement(current_landmarks, prev_landmarks)

#                     if movement < MOVEMENT_THRESHOLD:
#                         static_frame_count += 1

#                     prev_landmarks = current_landmarks

#             autism_ratio_hands = calculate_autism_ratio(static_frame_count, total_frame_count)

#             # -------- FACE ANALYSIS --------
#             results_face = face_mesh.process(frame_rgb)
#             if results_face.multi_face_landmarks:
#                 face_landmarks = results_face.multi_face_landmarks[0]
#                 nose_x = face_landmarks.landmark[1].x * frame.shape[1]
#                 nose_y = face_landmarks.landmark[1].y * frame.shape[0]
#                 nose_position = (nose_x, nose_y)

#                 if last_nose_position is not None:
#                     nose_change = np.linalg.norm(np.array(nose_position) - np.array(last_nose_position))
#                     if nose_change > movement_threshold:
#                         movement_counter += 1

#                 last_nose_position = nose_position

#             time_elapsed = time.time() - start_time
#             autism_ratio_face = calculate_autism_probability(movement_counter, time_elapsed, last_autism_probability)
#             last_autism_probability = autism_ratio_face

#     cap.release()

#     return {
#         "hands": round(autism_ratio_hands, 2),
#         "face": round(autism_ratio_face, 2)
#     }

# # ==============================
# # ROUTES
# # ==============================

# @app.route('/')
# def index():
#     return render_template('index.html')


# @app.route('/logon')
# def logon():
#     return render_template('signup.html')


# @app.route('/login')
# def login():
#     return render_template('signin.html')


# @app.route("/signup")
# def signup():
#     username = request.args.get('user', '')
#     name = request.args.get('name', '')
#     email = request.args.get('email', '')
#     number = request.args.get('mobile', '')
#     password = request.args.get('password', '')

#     con = sqlite3.connect('signup.db')
#     cur = con.cursor()
#     cur.execute("insert into info (user, email, password, mobile, name) VALUES (?, ?, ?, ?, ?)",
#                 (username, email, password, number, name))
#     con.commit()
#     con.close()

#     return render_template("signin.html")


# @app.route("/signin")
# def signin():
#     mail1 = request.args.get('user', '')
#     password1 = request.args.get('password', '')

#     con = sqlite3.connect('signup.db')
#     cur = con.cursor()
#     cur.execute("select user, password from info where user=? AND password=?", (mail1, password1))
#     data = cur.fetchone()
#     con.close()

#     if data:
#         return render_template("home.html")
#     return render_template("signin.html")


# # ==============================
# # QUESTIONNAIRE ML PREDICTION
# # ==============================

# def predict_from_model(model_path, features, doctors):
#     model = joblib.load(model_path)
#     prediction = model.predict([np.array(features)])

#     if prediction == 0:
#         output = "NO! You have no ASD based on the input provided."
#     else:
#         output = "YES! You may have ASD based on the input provided."

#     return render_template('prediction.html', output=output, doctors=doctors)


# @app.route('/predict', methods=['POST'])
# def predict():
#     features = [float(x) for x in request.form.values()]
#     return predict_from_model('Model/model_Adolescent_norm.sav', features, doctors1)


# @app.route('/predict1', methods=['POST'])
# def predict1():
#     features = [float(x) for x in request.form.values()]
#     return predict_from_model('Model/model_adults_mas.sav', features, doctors2)


# @app.route('/predict2', methods=['POST'])
# def predict2():
#     features = [float(x) for x in request.form.values()]
#     return predict_from_model('Model/model_child_mas.sav', features, doctors3)


# @app.route('/predict3', methods=['POST'])
# def predict3():
#     features = [float(x) for x in request.form.values()]
#     return predict_from_model('Model/model_toddler_mas.sav', features, doctors4)


# # ==============================
# # VIDEO ASD DETECTION ROUTE
# # ==============================

# @app.route('/video', methods=['GET', 'POST'])
# def video():
#     if request.method == 'POST':
#         file = request.files.get('video')

#         if not file or file.filename == '':
#             return "No video selected"

#         filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
#         file.save(filepath)

#         result = analyze_video(filepath)

#         return render_template('video_result.html', result=result)

#     return render_template('video_upload.html')


# # ==============================
# # HOME PAGES
# # ==============================

# @app.route('/home')
# def home():
#     return render_template('home.html')


# @app.route('/home1')
# def home1():
#     return render_template('home1.html')


# @app.route('/home2')
# def home2():
#     return render_template('home2.html')


# @app.route('/home3')
# def home3():
#     return render_template('home3.html')


# # ==============================
# # RUN APP
# # ==============================

# if __name__ == '__main__':
#     app.run(debug=True)
