import cv2 as cv

img = cv.imread('Resources/Photos/group 2.jpg')
cv.imshow('person',img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('gray',gray)

haar_cascade = cv.CascadeClassifier('haar_face.xml')

face_rect = haar_cascade.detectMultiScale(gray, 1.1, 3)

print(f'Number of faces found = {len(face_rect)}')

for (x,y,w,h) in face_rect:
    cv.rectangle(img, (x,y), (x+w,y+h), (0,255,0), 2 )

cv.imshow('detected', img)

cv.waitKey(0)   
