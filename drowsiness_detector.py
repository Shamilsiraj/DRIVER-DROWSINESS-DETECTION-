# drowsiness_detector.py

import cv2
import dlib
import numpy as np
from pygame import mixer
from imutils import face_utils
import os

def get_ear(eye):
    A = np.linalg.norm(eye[1] - eye[5])
    B = np.linalg.norm(eye[2] - eye[4])
    C = np.linalg.norm(eye[0] - eye[3])
    return (A + B) / (2.0 * C)

def start():
    mixer.init()

    # Check if alarm file exists
    alarm_path = "C:/Users/shamil/OneDrive/Desktop/driver drowsiness/alarm sounds/alarm.wav.mp3"
    if not os.path.exists(alarm_path):
        print("Alarm sound file not found.")
        return

    sound = mixer.Sound(alarm_path)

    thresh = 0.25
    frame_check = 20

    predictor_path = "shape_predictor_68_face_landmarks.dat"
    if not os.path.exists(predictor_path):
        print("Shape predictor file not found.")
        return

    detector = dlib.get_frontal_face_detector()
    predictor = dlib.shape_predictor(predictor_path)

    (lStart, lEnd) = face_utils.FACIAL_LANDMARKS_IDXS["left_eye"]
    (rStart, rEnd) = face_utils.FACIAL_LANDMARKS_IDXS["right_eye"]

    cap = cv2.VideoCapture(0)
    flag = 0
    status = "ACTIVE"

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        subjects = detector(gray, 0)

        for subject in subjects:
            shape = predictor(gray, subject)
            shape = face_utils.shape_to_np(shape)

            leftEye = shape[lStart:lEnd]
            rightEye = shape[rStart:rEnd]
            leftEAR = get_ear(leftEye)
            rightEAR = get_ear(rightEye)
            ear = (leftEAR + rightEAR) / 2.0

            if ear < thresh:
                flag += 1
                if flag >= frame_check:
                    if not mixer.get_busy():
                        sound.play()
                    status = "SLEEP"
            else:
                flag = 0
                status = "ACTIVE"

            # Draw the status on the screen
            color = (0, 255, 0) if status == "ACTIVE" else (0, 0, 255)
            cv2.putText(frame, f"STATUS: {status}", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

        cv2.imshow("Frame", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    start()
