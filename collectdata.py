# import os
# import cv2

# # Start video capture from the default camera (0 represents the first camera device)
# cap = cv2.VideoCapture(0)

# # Directory where images for each letter are saved
# directory = 'Image/'

# # Continuously capture frames from the webcam
# while True:
#     _, frame = cap.read()  # Read a frame from the video capture object

#     # Dictionary to count the number of images in each letter subdirectory
#     count = {
#         'a': len(os.listdir(directory + "/A")),
#         'b': len(os.listdir(directory + "/B")),
#         'c': len(os.listdir(directory + "/C")),
#     }

#     # Get dimensions of the captured frame
#     row = frame.shape[1]
#     col = frame.shape[0]

#     # Draw a white rectangle on the frame to mark the Region of Interest (ROI)
#     cv2.rectangle(frame, (0, 40), (300, 400), (255, 255, 255), 2)

#     # Display the main capture window and the ROI window
#     cv2.imshow("data", frame)
#     cv2.imshow("ROI", frame[40:400, 0:300])

#     # Crop the frame to show only the ROI area
#     frame = frame[40:400, 0:300]

#     # Check for key press to save the frame to corresponding letter folders
#     interrupt = cv2.waitKey(10)
#     if interrupt & 0xFF == ord('a'):
#         cv2.imwrite(directory + 'A/' + str(count['a']) + '.png', frame)
#     elif interrupt & 0xFF == ord('b'):
#         cv2.imwrite(directory + 'B/' + str(count['b']) + '.png', frame)
#     elif interrupt & 0xFF == ord('c'):
#         cv2.imwrite(directory + 'C/' + str(count['c']) + '.png', frame)

# # Release the video capture object and close all OpenCV windows
# cap.release()
# cv2.destroyAllWindows()

































import cv2
import os
import time
import uuid
import mediapipe as mp

# Setup MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=2, min_detection_confidence=0.5)
mp_draw = mp.solutions.drawing_utils

# Folder where data is stored
DATA_DIR = 'data'

# Ask which word to capture
word = input("Enter the word (folder name) for which you want to collect data: ")
save_path = os.path.join(DATA_DIR, word)

if not os.path.exists(save_path):
    os.makedirs(save_path)

cap = cv2.VideoCapture(0)
print("Starting in 5 seconds... Prepare the sign!")
time.sleep(5)

counter = 0
while counter < 29:
    ret, frame = cap.read()
    if not ret:
        break

    # Flip for mirror effect
    image = cv2.flip(frame, 1)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    result = hands.process(image_rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)

        # Save frame
        filename = os.path.join(save_path, f'{str(uuid.uuid1())}.jpg')
        cv2.imwrite(filename, image)
        counter += 1
        print(f"Captured frame {counter}")

    cv2.imshow("Data Collection", image)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
