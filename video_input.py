import numpy as np
import cv2 as cv

cap = cv.VideoCapture(0)

def click_detector(event, x, y, flags, param): #fare hareketi olduğunda çağırılacak fonksiyon
    if event == cv.EVENT_LBUTTONDOWN:
        b,g,r = frame[y,x]
        print(f"Left Click -> Pixel(X:{x}, Y:{y}) | B:{b}, G:{g}, R:{r} ")

cv.namedWindow("Kamera")
cv.setMouseCallback("Kamera", click_detector)

while True:
    ret,frame = cap.read()  #ret işlemin başarılı olup olmadığını belirtiyor
    cv.imshow("Kamera", frame)
    k = cv.waitKey(1)
    if k == ord('q') or k == ord('Q') :
        break

cap.release()
cv.destroyAllWindows()
