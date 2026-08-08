import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()
    if not success:
        break
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:
        for hand_id, hand_landmarks in enumerate(results.multi_hand_landmarks):
            handedness = results.multi_handedness[hand_id].classification[0].label
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS,
                landmark_drawing_spec=mp_draw.DrawingSpec(color=(0, 255, 0), thickness=2),
                connection_drawing_spec=mp_draw.DrawingSpec(color=(255, 0, 0), thickness=2)
            )

            height, width, _ = frame.shape
            finger_up = 0

            if handedness == 'Right':
                if hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x:
                    finger_up += 1
            else:
                if hand_landmarks.landmark[4].x > hand_landmarks.landmark[3].x:
                    finger_up += 1

            for top_id, low_id in [(8, 6), (12, 10), (16, 14), (20, 18)]:
                if hand_landmarks.landmark[top_id].y < hand_landmarks.landmark[low_id].y:
                    finger_up += 1

            text_y = 50 + hand_id * 30
            cv2.putText(frame, f"{handedness} Hand: {finger_up} fingers", (10, text_y), cv2.FONT_HERSHEY_SIMPLEX, 1,
                        (0, 255, 0), 2)
            for idx, landmark in enumerate(hand_landmarks.landmark):
                cx, cy = int(landmark.x * width), int(landmark.y * height)
                cv2.putText(
                    frame,
                    str(idx),
                    (cx + 10, cy + 5),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 0, 255),
                    1,
                    cv2.LINE_AA
                )

    cv2.imshow('Hand Tracking', frame)
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()