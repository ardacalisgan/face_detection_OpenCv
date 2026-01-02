import cv2 as cv
import numpy as np

blank = np.zeros((500,500,3), dtype='uint8')
# cv.imshow('blank',blank)

#paint the image a certain color
# blank[200:300, 300:400] = 0,255,0 #x ve y konumunu belirtir 200 den 300e kadar yani 299 olur
# cv.imshow('green',blank)

#draw a rectangle
# cv.rectangle(blank,(0,0),(blank.shape[1]//2,blank.shape[0]//2),(0,255,0),thickness=2)#cv.FIELD ve -1 bütün alanı doldur. 1.orjin 2.boyut 3.renl 4.kalınlık
# cv.imshow('rectangle',blank)

#draw a circle
# cv.circle(blank,(blank.shape[1]//2,blank.shape[0]//2),40,(0,0,255),thickness=2)
# cv.imshow('circle',blank)

#draw a line
# cv.line(blank,(0,0),(blank.shape[1]//2,blank.shape[0]//2),(0,255,0),thickness=2)
# cv.imshow('line',blank)

#write a text
cv.putText(blank, 'Hello', (255,255), cv.FONT_HERSHEY_TRIPLEX, 1.0, (0,255,0), 2)
cv.imshow('text',blank)

cv.waitKey(0) 