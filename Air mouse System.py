import cv2
import os
import pyautogui
from cvzone.HandTrackingModule import HandDetector

# 1. opening camera and hand detector
cap = cv2.VideoCapture(0)
cap.set(3, 1920)  # Width
cap.set(4, 1080)  # Height

detector = HandDetector(detectionCon=0.8, maxHands=1)

# reconging the real size of the screen so the cursor will move in every corner
screen_w, screen_h = pyautogui.size()

print("Activating mouse system ...")

while True:
    success, img = cap.read()
    # mirroring the webcam so the right hand will appear right 
    img = cv2.flip(img, 1)
    
    if success:
        h, w, c = img.shape
        
        # finding hand
        hands, img = detector.findHands(img)
        
        if hands:
            hand = hands[0]
            lmList = hand["lmList"]  # list of all 21 points on hand
            
            # 1. coordinates of index finger (8)
            x8, y8 = lmList[8][0], lmList[8][1]
            
            # changing the size of camera to the size of screen  (Mapping)
            mouse_x = int((x8 / w) * screen_w)
            mouse_y = int((y8 / h) * screen_h)
            
            # pointing mouse to the index finger
            pyautogui.moveTo(mouse_x, mouse_y)
            
            # 2. coordinates of thumb (4)
            x4, y4 = lmList[4][0], lmList[4][1]
            
            # finding the distance between the index finger and thumb 
            length, info, img = detector.findDistance((x4, y4), (x8, y8), img)
            
            # if the distance between the index and thumb is less than 30  , then click
            if length < 30:
                cv2.putText(img, "CLICK", (50, 50), cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)
                pyautogui.click()
                pyautogui.sleep(0.2)  # a little gap so avoiding multiple click
                
        cv2.imshow("Jarvis Mouse Controller", img)  # GOAT name 
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()

