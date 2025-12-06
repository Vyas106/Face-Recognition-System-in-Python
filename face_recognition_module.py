import face_recognition
import cv2
import os
import pickle
import numpy as np

ENCODINGS_PATH = "data/encodings/encodings.pkl"
FACES_DIR = "data/faces/"

# Encode all faces in the faces folder
def encode_faces():
    encoded_faces = {}
    for filename in os.listdir(FACES_DIR):
        if filename.endswith((".jpg", ".png")):
            path = os.path.join(FACES_DIR, filename)
            image = face_recognition.load_image_file(path)
            encoding = face_recognition.face_encodings(image)
            if encoding:
                encoded_faces[filename.split('.')[0]] = encoding[0]
    with open(ENCODINGS_PATH, 'wb') as f:
        pickle.dump(encoded_faces, f)
    print("Encodings saved successfully.")

# Recognize face from frame
def recognize_faces(frame):
    with open(ENCODINGS_PATH, 'rb') as f:
        encoded_faces = pickle.load(f)
    face_locations = face_recognition.face_locations(frame)
    face_encodings = face_recognition.face_encodings(frame, face_locations)

    names = []
    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces(list(encoded_faces.values()), face_encoding)
        name = "Unknown"
        face_distances = face_recognition.face_distance(list(encoded_faces.values()), face_encoding)
        if len(face_distances) > 0:
            best_match_index = np.argmin(face_distances)
            if matches[best_match_index]:
                name = list(encoded_faces.keys())[best_match_index]
        names.append(name)
    return face_locations, names
