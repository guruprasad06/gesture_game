import cv2
import mediapipe as mp
import pyautogui
import time

print("GESTURE CONTROLLER RUNNING - POSITION BASED VERSION")

# ---------------- CAMERA ----------------
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cap.set(3, 640)
cap.set(4, 480)

# ---------------- MEDIAPIPE ----------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.75,
    min_tracking_confidence=0.75
)
mp_draw = mp.solutions.drawing_utils

# ---------------- CONTROL SETTINGS ----------------
ACTION_DELAY = 0.7
LEFT_RIGHT_MARGIN = 120     # dead zone near center
SMOOTHING_FRAMES = 6

last_action_time = 0
left_frames = 0
right_frames = 0
current_action = "NONE"

# ---------------- FINGER COUNT (HAND-AGNOSTIC) ----------------
def count_fingers(hand):
    fingers = 0

    # Thumb (ignore left/right hand, use vertical movement)
    if abs(hand.landmark[4].x - hand.landmark[2].x) > 0.04:
        fingers += 1

    # Other fingers
    tips = [8, 12, 16, 20]
    for tip in tips:
        if hand.landmark[tip].y < hand.landmark[tip - 2].y:
            fingers += 1

    return fingers

# ---------------- MAIN LOOP ----------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    # ---------- STRONG CENTER LINE ----------
    cv2.line(frame, (w // 2, 0), (w // 2, h), (0, 0, 255), 7)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    current_time = time.time()

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

            palm_x = int(hand.landmark[9].x * w)
            fingers = count_fingers(hand)

            # ---------- JUMP ----------
            if fingers == 5 and current_time - last_action_time > ACTION_DELAY:
                pyautogui.press("up")
                current_action = "JUMP"
                last_action_time = current_time

            # ---------- SLIDE ----------
            elif fingers == 0 and current_time - last_action_time > ACTION_DELAY:
                pyautogui.press("down")
                current_action = "SLIDE"
                last_action_time = current_time

            # ---------- LEFT / RIGHT (POSITION BASED) ----------
            elif fingers in [2, 3, 4]:
                if palm_x < w // 2 - LEFT_RIGHT_MARGIN:
                    left_frames += 1
                    right_frames = 0
                    if left_frames >= SMOOTHING_FRAMES:
                        pyautogui.press("left")
                        current_action = "LEFT"
                        left_frames = 0

                elif palm_x > w // 2 + LEFT_RIGHT_MARGIN:
                    right_frames += 1
                    left_frames = 0
                    if right_frames >= SMOOTHING_FRAMES:
                        pyautogui.press("right")
                        current_action = "RIGHT"
                        right_frames = 0
                else:
                    left_frames = 0
                    right_frames = 0
            else:
                left_frames = 0
                right_frames = 0

            # ---------- DEBUG ----------
            cv2.putText(frame, f"Fingers: {fingers}", (20, 90),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
            cv2.putText(frame, f"Palm X: {palm_x}", (20, 120),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)

    cv2.putText(frame, f"Action: {current_action}", (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

    cv2.imshow("Gesture Game Controller", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
