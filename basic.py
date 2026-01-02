import cv2 as cv

img = cv.imread('Resources/Photos/park.jpg')
cv.imshow('park',img)

#converting to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('gray',gray)

#blur
blur = cv.GaussianBlur(img, (7,7), cv.BORDER_DEFAULT)
cv.imshow('blur',blur)

#edge cascade
canny = cv.Canny(blur, 125, 175)
cv.imshow('edge cascade',canny)

#dilating the image
dilated = cv.dilate(canny, (7,7), iterations=3)
cv.imshow('dilating', dilated)

#eroding the image
eroded = cv.erode(dilated, (7,7), iterations=3)
cv.imshow('eroded', eroded)

#resize
resized = cv.resize(img, (500,500), interpolation=cv.INTER_CUBIC)
cv.imshow('resized',resized)

#cropping
cropped = img[50:200, 200:400]
cv.imshow('cropped', cropped)

cv.waitKey(0)