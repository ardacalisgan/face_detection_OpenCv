import cv2 as cv 
import numpy as np

haar_cascade = cv.CascadeClassifier('haar_face.xml')

people = ['Ben Afflek', 'Elton John', 'Jerry Seinfield', 'Madonna', 'Mindy Kaling']
# features = np.load('features.py', allow_pickle=True) # Eğitilmiş yüz özelliklerini yükleme (şu an kapalı)
# labels = np.load('labels.py') # Özelliklere karşılık gelen etiketleri yükleme (şu an kapalı)

# LBPH (Local Binary Pattern Histogram) Yüz Tanıma Algoritması modelini oluşturur.
face_regonizer = cv.face.LBPHFaceRecognizer.create()
# Daha önce eğitilmiş model ağırlıklarını diskten (face_trained.yml dosyasından) yükler.
face_regonizer.read('face_trained.yml')

img = cv.imread(r'Resources/Faces/train/Ben Afflek/2.jpg')

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('gray', gray)

# Gri tonlamalı görüntüde yüzleri algılar.
# scaleFactor=1.1: Görüntü boyutunu her adımda %10 küçültür.
# minNeighbors=4: Bir yüz olarak kabul edilmesi için en az 4 komşu dikdörtgenin bulunması gerekir (yanlış pozitifleri azaltır).
faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4)

# Algılanan her bir yüz dikdörtgeni (x, y koordinatları, genişlik w, yükseklik h) için döngü başlatılır.
for (x,y,w,h) in faces_rect:
    # Algılanan yüz bölgesini (Region of Interest - ROI) gri tonlamalı görüntüden kesip çıkarır.
    faces_roi = gray[y:y+h, x:x+w]

    # Eğitilmiş model ile kesilen yüz (faces_roi) üzerinde tahminde bulunur.
    # label: Tahmin edilen kişinin sayısal etiketi (0, 1, 2, ...)
    # confidence: Tahminin güven düzeyi (0'a yakın = Yüksek Güven)
    label, confidence = face_regonizer.predict(faces_roi)
    
    # Konsola tahmin edilen kişinin adını ve güven düzeyini yazdırır (f-string kullanarak).
    print(f'Label = {people[label]} with a confidence of {confidence}')

    # Görüntü üzerine tanınan kişinin adını yazar.
    # NOT: (20,20) sabit konumu, yüzün üzerine yazmak için ideal değildir, ancak kodunuzda bu şekilde tanımlanmıştır.
    cv.putText(img, str(people[label]), (20,20), cv.FONT_HERSHEY_COMPLEX, 1.0, (0,255,0), thickness=2)
    # Algılanan yüz çevresine yeşil bir dikdörtgen çizer.
    cv.rectangle(img, (x,y), (x+w,x+h), (0,255,0), thickness=2)

cv.imshow('Detected Face', img)
cv.waitKey(0)