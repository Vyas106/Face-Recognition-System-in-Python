

import cv2
from face_recognition_module import encode_faces, recognize_faces
from database import init_db, mark_attendance
from utils import draw_boxes
import os

# Initialize database and directories
os.makedirs("data/encodings", exist_ok=True)
os.makedirs("logs/attendance_logs", exist_ok=True)
init_db()

# Encode all faces first
encode_faces()

# Start webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    face_locations, names = recognize_faces(frame)

    for name in names:
        if name != "Unknown":
            mark_attendance(name)

    frame = draw_boxes(frame, face_locations, names)
    cv2.imshow("Smart Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

