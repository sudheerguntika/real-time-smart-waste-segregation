import cv2
import numpy as np
import tensorflow as tf

MODEL_PATH = "waste_model.keras"

CLASS_NAMES = [
    "glass",
    "metal",
    "paper",
    "plastic"
]

model = tf.keras.models.load_model(MODEL_PATH, compile=False)

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    img = cv2.resize(frame, (224,224))

    img = img.astype("float32")

    img = np.expand_dims(img, axis=0)

    img = tf.keras.applications.mobilenet_v2.preprocess_input(img)

    prediction = model.predict(img, verbose=0)

    class_id = np.argmax(prediction)

    confidence = np.max(prediction) * 100

    label = CLASS_NAMES[class_id]

    cv2.putText(
        frame,
        f"{label} ({confidence:.2f}%)",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )

    cv2.imshow("Real-Time Waste Segregation", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()

cv2.destroyAllWindows()