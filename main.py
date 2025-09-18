from ultralytics import YOLO
import cv2
from datetime import datetime

model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture("Sample.mp4")
cv2.namedWindow("Detection System", cv2.WINDOW_NORMAL)

log_filename = f"detection_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
log_file = open(log_filename, 'w')
log_file.write("Object Detection Log\n")
log_file.write(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
log_file.write("="*50 + "\n\n")

frame_number = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_number += 1
    frame = cv2.resize(frame, (1280, 720))
    results = model(frame)
    annotated_frame = results[0].plot()

    people_count = 0
    car_count = 0
    bike_count = 0
    cycle_count = 0
    other_objects = {}

    for box in results[0].boxes:
        cls = int(box.cls[0])
        class_name = model.names[cls]

        if cls == 0:
            people_count += 1
        elif cls == 1:
            cycle_count += 1
        elif cls == 2:
            car_count += 1
        elif cls == 3:
            bike_count += 1
        else:
            if class_name in other_objects:
                other_objects[class_name] += 1
            else:
                other_objects[class_name] = 1

    if frame_number % 30 == 0:
        log_file.write(f"Frame {frame_number}:\n")
        log_file.write(f"  People: {people_count}\n")
        log_file.write(f"  Bicycles: {cycle_count}\n")
        log_file.write(f"  Motorcycles: {bike_count}\n")
        log_file.write(f"  Cars: {car_count}\n")
        
        if other_objects:
            for obj_name, count in other_objects.items():
                log_file.write(f"  {obj_name.title()}: {count}\n")
        
        log_file.write("\n")
        log_file.flush()

    count_text = f"People: {people_count} | Cycles: {cycle_count} | Bikes: {bike_count} | Cars: {car_count}"
    cv2.putText(annotated_frame, count_text, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow("Detection System", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    
    if cv2.getWindowProperty("Detection System", cv2.WND_PROP_VISIBLE) < 1:
        break

log_file.write("="*50 + "\n")
log_file.write("Detection Summary Complete\n")
log_file.write(f"Total frames processed: {frame_number}\n")
log_file.write(f"Ended at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
log_file.close()

print(f"Detection log saved to: {log_filename}")

log_file.write("="*50 + "\n")
log_file.write("Detection Summary Complete\n")
log_file.write(f"Total frames processed: {frame_number}\n")
log_file.write(f"Ended at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
log_file.close()

print(f"Detection log saved to: {log_filename}")

cap.release()
cv2.destroyAllWindows()