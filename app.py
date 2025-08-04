# # import cv2
# # import numpy as np
# # import mediapipe as mp
# # from tensorflow.keras.models import load_model
# # from collections import deque

# # # Load the trained model
# # model = load_model("model.h5")

# # # Sign labels – update this list to match your actual training labels
# # # actions = ['A', 'B', 'C']  # Replace with your full label set

# # actions = ['bye', 'good', 'hello', 'help', 'morning', 'no', 'sorry', 'thanks', 'welcome', 'yes']


# # # Initialize MediaPipe Hands
# # mp_hands = mp.solutions.hands
# # mp_drawing = mp.solutions.drawing_utils
# # hands = mp_hands.Hands(min_detection_confidence=0.5,
# #                        min_tracking_confidence=0.5)

# # # Initialize webcam
# # # Try 0, 1, 2... if one doesn't work
# # cap = cv2.VideoCapture(0)

# # # Sequence buffer for 30 frames
# # sequence = deque(maxlen=30)

# # while True:
# #     ret, frame = cap.read()
# #     print(f"Webcam read successful: {ret}")  # Debug webcam read status
# #     if not ret:
# #         print("Failed to access webcam.")
# #         break

# #     # Flip image for mirror view
# #     frame = cv2.flip(frame, 1)

# #     # Convert BGR to RGB for MediaPipe
# #     image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
# #     result = hands.process(image)

# #     if result.multi_hand_landmarks:
# #         for hand_landmarks in result.multi_hand_landmarks:
# #             mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

# #             # Extract 21 landmarks (x, y, z) => 63 values
# #             keypoints = []
# #             for lm in hand_landmarks.landmark:
# #                 keypoints.extend([lm.x, lm.y, lm.z])

# #             sequence.append(keypoints)

# #             # Predict if we have 30 frames collected
# #             if len(sequence) == 30:
# #                 input_data = np.expand_dims(sequence, axis=0)  # Shape: (1, 30, 63)
# #                 res = model.predict(input_data)[0]
# #                 predicted_class = np.argmax(res)
# #                 predicted_label = actions[predicted_class]
# #                 confidence = res[predicted_class]

# #                 print(f"Predicted: {predicted_label} ({confidence:.2f})")  # Console feedback

# #                 # Show on screen if confident
# #                 if confidence > 0.8:
# #                     cv2.putText(frame, f'{predicted_label} ({confidence:.2f})',
# #                                 (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)
# #     else:
# #         sequence.clear()  # Reset sequence if hand disappears

# #     # Show frame
# #     cv2.imshow("Sign Language Detector", frame)

# #     # Quit with 'q'
# #     if cv2.waitKey(10) & 0xFF == ord('q'):
# #         break

# # # Cleanup
# # cap.release()
# # cv2.destroyAllWindows()














# import cv2
# import numpy as np
# import mediapipe as mp
# from tensorflow.keras.models import load_model
# from collections import deque
# import pyttsx3  # NEW: Text-to-Speech

# # Load the trained model
# model = load_model("model.h5")

# # Word-level gesture labels
# actions = ['bye', 'good', 'hello', 'help', 'morning', 'no', 'sorry', 'thanks', 'welcome', 'yes']

# # Initialize MediaPipe Hands
# mp_hands = mp.solutions.hands
# mp_drawing = mp.solutions.drawing_utils
# hands = mp_hands.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5)

# # Initialize Text-to-Speech engine
# engine = pyttsx3.init()
# engine.setProperty('rate', 150)  # Speed of speech

# # Webcam input
# cap = cv2.VideoCapture(0)

# # Buffers
# sequence = deque(maxlen=30)
# last_spoken = None  # To avoid repeating the same word

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         print("Webcam error")
#         break

#     frame = cv2.flip(frame, 1)
#     image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#     result = hands.process(image)

#     if result.multi_hand_landmarks:
#         for hand_landmarks in result.multi_hand_landmarks:
#             mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

#             keypoints = []
#             for lm in hand_landmarks.landmark:
#                 keypoints.extend([lm.x, lm.y, lm.z])

#             sequence.append(keypoints)

#             if len(sequence) == 30:
#                 input_data = np.expand_dims(sequence, axis=0)
#                 res = model.predict(input_data)[0]
#                 predicted_class = np.argmax(res)
#                 predicted_label = actions[predicted_class]
#                 confidence = res[predicted_class]

#                 if confidence > 0.8:
#                     # Display on screen
#                     cv2.putText(frame, f'{predicted_label} ({confidence:.2f})',
#                                 (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)

#                     # Speak out loud if it's a new word
#                     if predicted_label != last_spoken:
#                         print(f"Speaking: {predicted_label}")
#                         engine.say(predicted_label)
#                         engine.runAndWait()
#                         last_spoken = predicted_label
#     else:
#         sequence.clear()

#     cv2.imshow("Sign Language Detector", frame)

#     if cv2.waitKey(10) & 0xFF == ord('q'):
#         break

# # Cleanup
# cap.release()
# cv2.destroyAllWindows()







import cv2
import numpy as np
import mediapipe as mp
from tensorflow.keras.models import load_model
from collections import deque
import pyttsx3
import time

# Load trained model
model = load_model("model.h5")

# Word-level gesture labels (update based on your model)
actions = ['bye', 'good', 'hello', 'help', 'morning', 'no', 'sorry', 'thanks', 'welcome', 'yes']

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5)

# Initialize Text-to-Speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Adjust speech speed

# Webcam
cap = cv2.VideoCapture(0)

# Buffers
sequence = deque(maxlen=30)
last_spoken = ""
last_spoken_time = 0
speak_cooldown = 2  # seconds

while True:
    ret, frame = cap.read()
    if not ret:
        print("Webcam error")
        break

    frame = cv2.flip(frame, 1)
    image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(image)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            keypoints = []
            for lm in hand_landmarks.landmark:
                keypoints.extend([lm.x, lm.y, lm.z])

            sequence.append(keypoints)

            if len(sequence) == 30:
                input_data = np.expand_dims(sequence, axis=0)  # (1, 30, 63)
                res = model.predict(input_data)[0]
                predicted_class = np.argmax(res)
                predicted_label = actions[predicted_class]
                confidence = res[predicted_class]

                if confidence > 0.8:
                    # Show prediction on screen
                    cv2.putText(frame, f'{predicted_label} ({confidence:.2f})',
                                (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)

                    current_time = time.time()

                    # Speak only if it's a new word or cooldown has passed
                    if predicted_label != last_spoken or (current_time - last_spoken_time > speak_cooldown):
                        print(f"Speaking: {predicted_label}")
                        engine.say(predicted_label)
                        engine.runAndWait()
                        last_spoken = predicted_label
                        last_spoken_time = current_time
    else:
        sequence.clear()

    cv2.imshow("Sign Language Detector", frame)

    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
