import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import cv2
from ultralytics import YOLO

# Modeli yükle
model = YOLO("yolov8n.pt") 

cap = cv2.VideoCapture("trafik.mp4")

# AYARLAR
cizgi_y = 345 
tolerans = 20   

sayilan_idler = [] 
giren_arac_sayisi = 0

while True:
    ret, frame = cap.read()
    if not ret: break

    frame = cv2.resize(frame, (1024, 768))

    
    results = model.track(frame, persist=True, verbose=False, conf=0.3, classes=[2, 3, 5, 7])


    if results[0].boxes.id is not None:
        boxes = results[0].boxes.xyxy.cpu().numpy().astype(int)
        ids = results[0].boxes.id.cpu().numpy().astype(int)

        for box, id in zip(boxes, ids):
            x1, y1, x2, y2 = box
           
            cx = int((x1 + x2) / 2)
            cy = int((y1 + y2) / 2)

           
            if (cizgi_y - tolerans) < cy < (cizgi_y + tolerans):
                if id not in sayilan_idler:
                    giren_arac_sayisi += 1
                    sayilan_idler.append(id)
           
            # Görselleştirme: Kutu ve ID çiz
            cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
            cv2.putText(frame, f"ID:{id}", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1) # Merkez noktası

   
    cv2.line(frame, (0, cizgi_y), (1024, cizgi_y), (0, 255, 255), 2) # Sarı çizgi
    cv2.putText(frame, f"SAYILAN: {giren_arac_sayisi}", (50, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)

    cv2.imshow("YOLOv8 Sayac Test", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()