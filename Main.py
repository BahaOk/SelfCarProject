import cv2
from SeritGoruntu import SeritTakip
from Servo_Kontrol import ServoKontrol

serit = SeritTakip()
servo = ServoKontrol()

cap = cv2.VideoCapture(0)

try:
    while True:
        ret,frame = cap.read()
        if not ret:
            print("Kamera Verisi Alınamadı")
            break

        ##Karar Kısımları
        serit = serit.get_lines(frame)
        karar = serit.get_steering_decision(serit,frame[1],frame.shape[0])

        if karar == "Saga don":
            servo.saga_don()
        elif karar == "Sola don":
            servo.sola_don()
        elif karar == "Duz git":
            servo.duz_git()
        else:
            print("Serit Bulunamadı, hareket yok")


        cv2.putText(frame,f"YON: {karar}",(20,50),cv2.FONT_HERSHEY_SIMPLEX,1.2,(0,255,0),3)
        cv2.imshow("Serit Takibi",frame)

        # q ile çık 
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

except KeyboardInterrupt:
    print("Klavye ile durduruldu.")

finally: 
    cap.release()
    cv2.destroyAllWindows()
    servo.temizle()
