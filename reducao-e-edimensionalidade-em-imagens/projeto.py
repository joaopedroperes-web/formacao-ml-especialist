import cv2 as cv
import numpy as np
import sys
 
img = cv.imread("harry-potter.jpeg")
 
if img is None:
    sys.exit("Imagem não encontrada.")

img = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
blur = cv.GaussianBlur(img, (7, 7), 0)
(T, bin) = cv.threshold(blur, 160, 255, cv.THRESH_BINARY)
(T, binI) = cv.threshold(blur, 160, 255, cv.THRESH_BINARY_INV)
resultado = np.vstack ([np.hstack([blur, bin]), np.hstack([binI, cv.bitwise_and(img, img, mask = binI)])])

cv.imshow("Display window", resultado)
k = cv.waitKey(0)
