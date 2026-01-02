import cv2 as cv
import numpy as np

img = cv.imread('Resources/Photos/cats.jpg')
cv.imshow('cats',img)

blank = np.zeros(img.shape, dtype='uint8')
cv.imshow('blank',blank)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('gray',gray)

blur = cv.GaussianBlur(gray, (7,7), cv.BORDER_DEFAULT)
cv.imshow('blur',blur)

canny = cv.Canny(blur, 125, 175)
cv.imshow('canny edges',canny)

# ret, thresh = cv.threshold(gray, 125,175, cv.THRESH_BINARY)
# cv.imshow('threshhold', thresh)

contours, hierarchies = cv.findContours(canny, cv.RETR_LIST, cv.CHAIN_APPROX_SIMPLE)
print(f'{len(contours)} counter(s) found!')

cv.drawContours(blank, contours, -1, (255,255,255), 1)
cv.imshow('sa',blank)

cv.waitKey(0)