import cv2 as cv
import numpy as np

img = cv.imread('Resources/Photos/park.jpg')
cv.imshow('park',img)

def translate (img, x, y):
    transMat = np.float32([[1,0,x],[0,1,y]])
    dimensions = (img.shape[1], img.shape[0])
    return cv.warpAffine(img, transMat, dimensions)

# -x --> left
# -y --> up
# x --> right
# y --> down

translated = translate(img, -100 ,100)
cv.imshow('translated',translated)  

#rotation
def rotate(img, angle, rotPoint=None):
    (heigth,width) = img.shape[:2]

    if rotPoint is None:
        rotPoint = (width//2, heigth//2)
    
    rotMat = cv.getRotationMatrix2D(rotPoint, angle, 1.0)
    dimensions = (width,heigth)
    return cv.warpAffine(img,rotMat, dimensions)

rotated = rotate(img, -45)
cv.imshow('rotated', rotated)

rotated_rotated = rotate(img,-90)
cv.imshow('rotatedagain', rotated_rotated)

#resize
resized = cv.resize(img, (500,500), interpolation=cv.INTER_CUBIC)
cv.imshow('resized',resized)

#Flipping
flipped = cv.flip(img, 1)
cv.imshow('flipped',flipped)

#cropping
cropped = img[50:200, 200:400]
cv.imshow('cropped', cropped)

cv.waitKey(0)