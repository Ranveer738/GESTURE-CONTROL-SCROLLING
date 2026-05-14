import cv2
import mediapipe as mp
import pyautogui
import time

mp_hands=mp.solutions.hands
hands=mp_hands.Hands(max_num_hands=1,min_detection_confidence=0.8)
pyautogui.PAUSE=0

cap=cv2.VideoCapture(0)
lasty=0


while True:
    ok,img=cap.read()
    if not ok: break
    img=cv2.resize(img,(500,500))

    img=cv2.flip(img,1)
    rgb1=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    res=hands.process(rgb1)
    gesture="None"
    if res.multi_hand_landmarks:
        hand=res.multi_hand_landmarks[0]
        lm=hand.landmark
        if lm[8].y<lm[6].y and lm[12].y<lm[10].y:
            gesture="up"
            if time.time()-lasty>1:
                pyautogui.scroll(300)
                lasty=time.time()
        elif lm[8].y>lm[6].y and lm[12].y>lm[10].y:
            gesture="down"
            if time.time()-lasty>1:
                pyautogui.scroll(-300)
                lasty=time.time()
    cv2.putText(img,gesture,(20,50),cv2.FONT_HERSHEY_COMPLEX,0.7,(0,123,246),2)
    cv2.imshow("Gesture Scroll Control",img)
    if cv2.waitKey(1)==ord('q'):
        break
cap.release()
cv2.destroyAllWindows()







            
        

            
    



