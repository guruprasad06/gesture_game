import cv2
import mediapipe as mp

# ---------------- CAMERA ----------------
cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

# ---------------- MEDIAPIPE ----------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

# ---------------- FINGER COUNT ----------------
def count_fingers(hand, hand_label="Right"):
    fingers = []

    # Thumb
    if hand_label == "Right":
        fingers.append(1 if hand.landmark[4].x < hand.landmark[3].x else 0)
    else:
        fingers.append(1 if hand.landmark[4].x > hand.landmark[3].x else 0)

    # Other fingers
    tips = [8, 12, 16, 20]
    for tip in tips:
        fingers.append(1 if hand.landmark[tip].y < hand.landmark[tip - 2].y else 0)

    return fingers.count(1)

# ---------------- MAIN LOOP ----------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for idx, hand_landmarks in enumerate(result.multi_hand_landmarks):
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            hand_label = "Right"
            if result.multi_handedness:
                hand_label = result.multi_handedness[idx].classification[0].label
            fingers = count_fingers(hand_landmarks, hand_label)
            cv2.putText(frame, f"Fingers: {fingers}", (20,50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.imshow("Camera Test", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
