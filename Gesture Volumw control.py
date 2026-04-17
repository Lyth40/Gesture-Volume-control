import cv2 
import time
import numpy as np 
from cvzone.HandTrackingModule import HandDetector
import math
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

#############################
wCam,hCam = 640 , 480 
#############################



cap = cv2.VideoCapture(0,cv2.CAP_DSHOW)
cap.set(3,wCam)
cap.set(4,hCam)
pTime=0

devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(
    IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = interface.QueryInterface(IAudioEndpointVolume)
volRange = volume.GetVolumeRange()
minVol = volRange[0]
maxvol = volRange[1]

                                  
detector = HandDetector(maxHands=1,detectionCon=0.8)

while True:
    success, img = cap.read()
    hands,img = detector.findHands(img)
    if len(hands):
        X_thump , Y_thump = hands[0]["lmList"][4][0],hands[0]["lmList"][4][1]
        X_index , Y_index = hands[0]["lmList"][8][0],hands[0]["lmList"][8][1]
        cx,cy = (X_index+X_thump) // 2,(Y_index+Y_thump) // 2
        
        cv2.circle(img,(X_thump,Y_thump),5,(0,255,0),cv2.FILLED)
        cv2.circle(img,(X_index,Y_index),5,(0,255,0),cv2.FILLED)
        cv2.circle(img,(cx,cy),5,(0,255,0),cv2.FILLED)
        cv2.line(img,(X_thump,Y_thump),(X_index,Y_index),(255,0,0),3)
        
        length = math.hypot(X_index-X_thump,Y_index-Y_thump)
        print(length)

        # Hand rang 50   140 
        # volume range -65 0
        vol = np.interp(length,[20 , 140],[minVol,maxvol])
        volume.SetMasterVolumeLevel(vol,None)

    cTime = time.time()
    fps = 1/(cTime-pTime)
    pTime=cTime



    cv2.putText(img,f'FPS:{int(fps)}',(40,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,0,255),3)
    cv2.imshow("IMG",img)
    if cv2.waitKey(1) == ord('q'):
        break