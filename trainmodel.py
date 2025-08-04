# from function import *  # Import custom helper functions
# from sklearn.model_selection import train_test_split  # To split data for training and testing
# from keras.utils import to_categorical  # For encoding labels
# from keras.models import Sequential  # Sequential model architecture
# from keras.layers import LSTM, Dense  # Layers for the model
# from keras.callbacks import TensorBoard  # For logging and monitoring training progress
# import numpy as np
# import os

# # Map actions to numeric labels
# label_map = {label: num for num, label in enumerate(actions)}

# # Load and pad sequences for model input
# sequences, labels = [], []
# for action in actions:
#     for sequence in range(no_sequences):
#         window = []
#         for frame_num in range(sequence_length):
#             npy_path = os.path.join(DATA_PATH, action, str(sequence), f"{frame_num}.npy")
#             if os.path.exists(npy_path):
#                 res = np.load(npy_path, allow_pickle=True)  # Load frame keypoints
#                 window.append(res)
#             else:
#                 window.append(np.zeros(21 * 3))  # Pad missing frames with zero keypoints

#         sequences.append(window)
#         labels.append(label_map[action])

# # Prepare training and testing data
# X = np.array(sequences)  # Input data
# y = to_categorical(labels).astype(int)  # Labels in categorical format
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.05, stratify=y)

# log_dir = os.path.join('Logs')  # Log directory for TensorBoard
# tb_callback = TensorBoard(log_dir=log_dir)  # Initialize TensorBoard callback

# # Define the LSTM model architecture
# model = Sequential([
#     LSTM(64, return_sequences=True, activation='relu', input_shape=(sequence_length, 21 * 3)),  # First LSTM layer
#     LSTM(128, return_sequences=True, activation='relu'),  # Second LSTM layer
#     LSTM(64, return_sequences=False, activation='relu'),  # Third LSTM layer
#     Dense(64, activation='relu'),  # Fully connected layer with 64 units
#     Dense(32, activation='relu'),  # Fully connected layer with 32 units
#     Dense(len(actions), activation='softmax')  # Output layer with softmax for action classification
# ])

# # Compile the model with optimizer, loss function, and evaluation metric
# model.compile(optimizer='Adam', loss='categorical_crossentropy', metrics=['categorical_accuracy'])

# # Train the model with training data and TensorBoard callback
# model.fit(X_train, y_train, epochs=200, callbacks=[tb_callback], validation_data=(X_test, y_test))
# model.summary()  # Print the model architecture summary

# # Save the model architecture and weights
# model_json = model.to_json()  # Serialize model to JSON
# with open("model.json", "w") as json_file:
#     json_file.write(model_json)
# model.save('model.h5')  # Save model weights
# print("Model saved successfully.")






















# import os
# import numpy as np
# import mediapipe as mp
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import LabelEncoder
# from tensorflow.keras.utils import to_categorical
# from tensorflow.keras.models import Sequential
# from tensorflow.keras.layers import LSTM, Dense
# import cv2
# import pickle

# # Define the path
# DATA_DIR = "data"

# # Initialize MediaPipe
# mp_hands = mp.solutions.hands
# hands = mp_hands.Hands(static_image_mode=True, max_num_hands=1)
# mp_drawing = mp.solutions.drawing_utils

# # Step 1: Load Data
# X, y = [], []
# for label in os.listdir(DATA_DIR):
#     folder_path = os.path.join(DATA_DIR, label)
#     for file in os.listdir(folder_path):
#         image_path = os.path.join(folder_path, file)
#         image = cv2.imread(image_path)
#         image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
#         result = hands.process(image_rgb)

#         if result.multi_hand_landmarks:
#             landmarks = []
#             for hand_landmark in result.multi_hand_landmarks:
#                 for lm in hand_landmark.landmark:
#                     landmarks.extend([lm.x, lm.y, lm.z])
#             X.append(landmarks)
#             y.append(label)

# # Step 2: Prepare the data
# X = np.array(X)
# le = LabelEncoder()
# y_encoded = le.fit_transform(y)
# y_categorical = to_categorical(y_encoded)

# # Save label encoder for prediction later
# with open('label_encoder.pkl', 'wb') as f:
#     pickle.dump(le, f)

# # Step 3: Train/Test Split
# X_train, X_test, y_train, y_test = train_test_split(X, y_categorical, test_size=0.2, random_state=42)

# # Step 4: Build Model
# model = Sequential()
# model.add(LSTM(64, return_sequences=True, input_shape=(X.shape[1], 1)))
# model.add(LSTM(32))
# model.add(Dense(32, activation='relu'))
# model.add(Dense(y_categorical.shape[1], activation='softmax'))

# model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# # Reshape X for LSTM
# X_train = X_train.reshape(X_train.shape[0], X_train.shape[1], 1)
# X_test = X_test.reshape(X_test.shape[0], X_test.shape[1], 1)

# # Step 5: Train
# model.fit(X_train, y_train, epochs=30, validation_data=(X_test, y_test))

# # Save model
# model.save("asl_model.h5")
# print("✅ Model trained and saved successfully!")









import os
import numpy as np
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from tensorflow.keras.callbacks import EarlyStopping
import pickle

DATA_PATH = "data"
SEQUENCE_LENGTH = 30  # Each gesture = 30 frames

# Step 1: Load Data and Labels
X, y = [], []

actions = os.listdir(DATA_PATH)  # Automatically get gesture folder names
actions.sort()  # Keep order consistent

for action in actions:
    folder_path = os.path.join(DATA_PATH, action)
    for file in os.listdir(folder_path):
        filepath = os.path.join(folder_path, file)
        sequence = np.load(filepath)  # Assuming each file is a .npy with (30, 63)
        X.append(sequence)
        y.append(action)

X = np.array(X)
y = np.array(y)

# Step 2: Encode Labels
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)
y_categorical = to_categorical(y_encoded)

# Save label encoder for use in app.py
with open("label_encoder.pkl", "wb") as f:
    pickle.dump(label_encoder, f)

# Step 3: Define the LSTM Model
model = Sequential()
model.add(LSTM(64, return_sequences=True, activation='relu', input_shape=(SEQUENCE_LENGTH, 63)))
model.add(LSTM(128, return_sequences=False, activation='relu'))
model.add(Dense(64, activation='relu'))
model.add(Dense(len(actions), activation='softmax'))

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# Step 4: Train the Model
model.fit(X, y_categorical, epochs=50, batch_size=16, callbacks=[EarlyStopping(patience=5)])

# Step 5: Save the Model
model.save("model.h5")

print("✅ Training complete. Model saved as model.h5")
print("✅ Trained on actions:", actions)
