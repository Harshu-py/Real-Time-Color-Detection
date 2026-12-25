import cv2
import numpy as np
img = cv2.VideoCapture(0)
color = [[44,39,40,89,255,255]]                 #0,32,145,255,51,255  [0,145,51,32,255,255],  [0,232,255],
mycolor = [[0,255,14]]
mypoints=[]
def mask(HSV,color,mycolor):
    count=0
    points = []
    for color1 in color:
        lower = np.array([color1[0:3]])
        upper = np.array([color1[3:6]])
        mask1 = cv2.inRange(HSV,lower,upper)
        x, y = countours(mask1)

        cv2.circle(imagecopy, (x, y), 10, (mycolor[count]), -1)
        if x!=0 and y!=0:
            points.append([x,y,count])
        count+=1

    return points

def draw(mypoints,mycolor):
    for point in mypoints:
        cv2.circle(imagecopy,(point[0],point[1]),10,(mycolor[point[2]]),-1)
def countours (img):
    countours1,_ = cv2.findContours(img,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)

    x,y,w,h=0,0,0,0
    for cnt in countours1:

        area = cv2.contourArea(cnt)
        if area > 500:
            cv2.drawContours(imagecopy,cnt,-1,(0,0,255),2)
            # cv2.imshow("mask", img)
            length = cv2.arcLength(cnt,True)
            approx = cv2.approxPolyDP(cnt,0.005*length,True)
            # print(len(approx))
            x,y,w,h = cv2.boundingRect(approx)
    return x+w//2,y

while True:
    _,frame = img.read()
    imagecopy = frame.copy()
    HSV = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    mask(HSV,color,mycolor)


    newpoint = mask(HSV,color,mycolor)
    if len(newpoint)!=0:
        for pts in newpoint:
            mypoints.append(pts)
    if len(mypoints)!=0:
        draw(mypoints,mycolor)
    # cv2.imshow("HSV",HSV)
    # cv2.imshow("output",frame)
    cv2.imshow("imgcopy",imagecopy)
    # print(mask(HSV,color,mycolor))
    # print(mypoints)
    if cv2.waitKey(1) & 0xff == ord("q"):
        break