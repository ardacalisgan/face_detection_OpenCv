import cv2 as cv
import numpy as np

img = cv.imread('Resources/Photos/cats.jpg')

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('gray',gray)

#Laplacian ani renk değişimlerini alıglayıp onları 255 e çeker e bu sayede kenarları algılar
lap = cv.Laplacian(gray, cv.CV_64F)
lap = np.uint8(np.absolute(lap))
cv.imshow('lap', lap)

#sobel 
sobelx = cv.Sobel(gray, cv.CV_64F, 1, 0)
sobely = cv.Sobel(gray, cv.CV_64F, 0, 1)

sobelx = cv.convertScaleAbs(sobelx)
sobely = cv.convertScaleAbs(sobely)

combined_sobel =cv.bitwise_or(sobelx, sobely)

cv.imshow('xy',combined_sobel)
cv.imshow('x',sobelx)
cv.imshow('y',sobely)

cv.waitKey(0)
cv.destroyAllWindows()