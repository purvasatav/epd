import pickle
import cv2
import mediapipe as mp
import numpy as np

# Load your model
model_dict = pickle.load(open('./model.p', 'rb'))
model = model_dict['model']

cap = cv2.VideoCapture(0)
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, min_detection_confidence=0.3)

labels_dict = {0: 'A', 1: 'B', 2: 'L'} # Map your classes to letters

while True:
    ret, frame = cap.read()
    # 1. Process frame with MediaPipe
    # 2. Get landmarks
    # 3. prediction = model.predict([landmarks_list])
    # 4. Draw UI (Character, Suggestions, etc.)
    
    cv2.imshow('ASL Detector', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break