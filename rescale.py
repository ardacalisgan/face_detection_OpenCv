import cv2 as cv

# img = cv.imread('Resources/Photos/cat.jpg')

# cv.imshow('cat',img)


def rescaleFrame (frame, scale = 0.75):
    #bu foto video ve canlı videolarda geçerli
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)
    dimensions = (width,height)

    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)

def cahngeRes(width,height):
    #sadece canlı videolarda geçerli
    capture.set(3,width)
    capture.set(4,height)

capture = cv.VideoCapture('Resources/Videos/dog.mp4')
while True:
    isTrue, frame = capture.read()
    frame_rasize = rescaleFrame(frame)

    cv.imshow('Video', frame)
    cv.imshow('Video2', frame_rasize)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break

capture.release()
cv.destroyAllWindows()

