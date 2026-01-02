import cv2 as cv

img = cv.imread('Resources/Photos/cats.jpg')
cv.imshow('cats',img)

#averaging
average = cv.blur(img, (7,7))   
cv.imshow('average',average)

#Guassian Blur
guassian = cv.GaussianBlur(img, (7,7), 0)
cv.imshow('Guassian Blur',guassian)

#Median Blur
median = cv.medianBlur(img, 3)
cv.imshow('Median blur',median)

#Bilateral Blur
bilateral = cv.bilateralFilter(img, 10, 35, 25)
cv.imshow('Bilateral Blur', bilateral)

cv.waitKey(0)