
import cv2 # membuka kamera
import mediapipe as mp # mendeteksi jari
from math import hypot # teory pythagoras = sisi miring
import screen_brightness_control as sbc
import numpy as np # interpolasi np.interp


camera = cv2.VideoCapture(0)
mpHands = mp.solutions.hands
hands = mpHands.Hands()
mpDraw = mp.solutions.drawing_utils


while True:
    status, frame = camera.read() 
    #RGB
    imgRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(imgRGB) # result berarti isinya list dan didalem list ada tuplle kah berarti kak? terus list yg berisi tuple tersebut di  simpan sama variable handlandmark, lalu id dan value dari tuple yang ada di handlandmark di akses sama variable id dan landmark kah kak?
    
    # Mendeteksi jari & tangan
    lm_list = []
    if result.multi_hand_landmarks: # ketika kosong[] -> false, ketika isi[1] -> true
        for handlandmark in result.multi_hand_landmarks:
            # print(handlandmark)
            for id, lm in enumerate(handlandmark.landmark): # uhmm jadiii semisal dapet x nya 0.57 trus y nya 0.72 gitu, itu berarti 57% dari Panjang camera aslinya kita, kalo yg nilai y mewakili 72% tinggi asli camera kita, trus karena ukuran camera orang beda beda di normaliasi Panjang dan lebarnya jadi 1 semua agar sama, apakah benar begitu kak?
                h, w, _ = frame.shape  # h, w, color_channel                  
                cx = int(lm.x*w) #lm.x = 0.60 * 480 = 
                cy = int(lm.y*h)
                lm_list.append([id, cx, cy])

                # menggambar tangan
                mpDraw.draw_landmarks(frame, handlandmark, mpHands.HAND_CONNECTIONS) 

    if lm_list != []:
        x1 = lm_list[4][1] # jempol = 4
        y1 = lm_list[4][2]
        x2 = lm_list[8][1] # telunjuk = 8
        y2 = lm_list[8][2]

        # Circle
        cv2.circle(frame, (x1, y1), 4, (255, 0, 0), thickness=-1)
        cv2.circle(frame, (x2, y2), 4, (255, 0, 0), thickness=-1)
        cv2.line(frame, (x1, y1), (x2, y2), (255, 0, 0), thickness=3)

        #
        hypotenuse = hypot(x2-x1, y2-y1)
        
        bright = np.interp(hypotenuse, [15, 200], [0, 100]) # 200 = 100%, 15 = 0% brightnesnya

        print(bright, hypotenuse)
        sbc.set_brightness(int(bright))

    cv2.imshow('Screen Brightness Control', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()