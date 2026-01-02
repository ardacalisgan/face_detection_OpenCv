import os
import cv2 as cv
import numpy as np

people = ['Ben Afflek', 'Elton John', 'Jerry Seinfield', 'Madonna', 'Mindy Kaling']
DIR = r'Resources\Faces\train'

haar_cascade = cv.CascadeClassifier('haar_face.xml')

features = []
labels = []

def create_train():   
    for person in people: #burda people içindeki personları ayırmak için for döngüsüne sokuyoru
        path = os.path.join(DIR, person)
        label = people.index(person) #burda personları etiketliyoruz

        for img in os.listdir(path):  #her personun resmine giriyoz teker teker
            img_path = os.path.join(path, img) #Görüntü dosyasının tam yolunu oluşturur

            img_array = cv.imread(img_path) #matrixe çevirir görüntürü

            if img_array is None:
                continue

            gray = cv.cvtColor(img_array, cv.COLOR_BGR2GRAY) 

            faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3) #yüz algılama sistemi

            for (x,y,w,h) in faces_rect:
                faces_roi = gray[y:y+h, x:x+w] #Algılanan yüzün bulunduğu bölgeyi (ROI) gri tonlamalı görüntüden kesip çıkarır
                features.append(faces_roi) #yüz bölgeleri
                labels.append(label) #yüzün ait olduğu etiket

create_train()
print('Training done ------------')

features = np.array(features, dtype='object') #np dizisine dönüşür
labels = np.array(labels) #np dizisine dönüşür

faces_regonizer = cv.face.LBPHFaceRecognizer_create() #Yerel İkili Örüntü Histogramı (Local Binary Pattern Histogram - LBPH) algoritmasını kullanarak yeni bir yüz tanıma modeli oluşturur

#train the regonizer on the features list and the labels list
faces_regonizer.train(features, labels)#Tanıyıcıyı (Recognizer) hazırlanan veriler üzerinde eğitir

faces_regonizer.save('face_trained.yml')

np.save('features.npy',features)
np.save('labels.npy', labels)