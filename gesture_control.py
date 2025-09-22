
import cv2
from cvzone.HandTrackingModule import HandDetector
import pyautogui
import time

# Webcam
cap = cv2.VideoCapture(0)
cap.set(3, 640)  # Width
cap.set(4, 480)  # Height

detector = HandDetector(detectionCon=0.8, maxHands=1)

# Screen size
screen_width, screen_height = pyautogui.size()

# To avoid multiple triggers
prev_action_time = 0
action_delay = 1  # seconds

while True:
    success, img = cap.read()
    hands, img = detector.findHands(img)

    if hands:
        hand = hands[0]
        lmList = hand["lmList"]  # Landmark list
        fingers = detector.fingersUp(hand)

        # Mouse movement using index finger tip (landmark 8)
        if lmList:
            x, y = lmList[8][0], lmList[8][1]

            # Convert webcam coordinates to screen coordinates
            screen_x = int(screen_width * (x / 640))
            screen_y = int(screen_height * (y / 480))

            pyautogui.moveTo(screen_x, screen_y)

        current_time = time.time()
        
        # Scroll Up (All fingers up)
        if fingers == [1, 1, 1, 1, 1] and current_time - prev_action_time > action_delay:
            print("Scrolling Up")
            pyautogui.scroll(500)
            prev_action_time = current_time

        # Scroll Down (Fist)
        elif fingers == [0, 0, 0, 0, 0] and current_time - prev_action_time > action_delay:
            print("Scrolling Down")
            pyautogui.scroll(-500)
            prev_action_time = current_time

        # Switch Tab (Only index)
        elif fingers == [0, 1, 0, 0, 0] and current_time - prev_action_time > action_delay:
            print("Next Tab")
            pyautogui.hotkey('ctrl', 'tab')
            prev_action_time = current_time

        # Close Tab (Only middle)
        elif fingers == [0, 0, 1, 0, 0] and current_time - prev_action_time > action_delay:
            print("Close Tab")
            pyautogui.hotkey('ctrl', 'w')
            prev_action_time = current_time

        # Left Click (Index + Middle up)
        elif fingers == [0, 1, 1, 0, 0] and current_time - prev_action_time > action_delay:
            print("Left Click")
            pyautogui.click()
            prev_action_time = current_time

    cv2.imshow("Gesture Control", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
