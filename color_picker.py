import cv2
import numpy as np
hight = 480
width = 640
cap = cv2.VideoCapture("http://10.239.74.109:8080/video")  #0,32,145,255,51,255
cap.set(3, width)
cap.set(4, hight)
def empty(a):
    pass
cv2.namedWindow("Trackbar")
cv2.resizeWindow("Trackbar",640,480)

cv2.createTrackbar("HUE MIN","Trackbar",0,179,empty)
cv2.createTrackbar("HUE MAX","Trackbar",179,179,empty)
cv2.createTrackbar("SAT MIN","Trackbar",0,255,empty)
cv2.createTrackbar("SAT MAX","Trackbar",255,255,empty)
cv2.createTrackbar("VAL MIN","Trackbar",0,255,empty)
cv2.createTrackbar("VAL MAX","Trackbar",255,255,empty)

while True:
    isTrue , frame = cap.read()
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    h_min = cv2.getTrackbarPos(("HUE MIN"), "Trackbar")
    h_max = cv2.getTrackbarPos(("HUE MAX"), "Trackbar")
    s_min = cv2.getTrackbarPos(("SAT MIN"), "Trackbar")
    s_max = cv2.getTrackbarPos(("SAT MAX"), "Trackbar")
    v_min = cv2.getTrackbarPos(("VAL MIN"), "Trackbar")
    v_max = cv2.getTrackbarPos(("VAL MAX"), "Trackbar")

    lower = np.array([h_min,s_min,v_min])
    upper = np.array([h_max,s_max,v_max])

    mask = cv2.inRange(hsv, lower, upper)

    cv2.imshow("Mask",mask)
    cv2.imshow("hsv",hsv)
    cv2.imshow("Output",frame)

    if cv2.waitKey(1) & 0xff == ord("q"):
        break