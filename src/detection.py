import cv2
import time
from ultralytics import YOLO
import math


model = YOLO("best (1).pt")


cap = cv2.VideoCapture(0)

SORT_LINE_X = 900
BELT_SPEED = 300   

tracked_objects = []


last_positions = []
MIN_DISTANCE = 80


def trigger_action(cls):
    if cls == "Polymeric Materials":
        print("🔥 Jet 1 → Plastic bin")
    elif cls == "Paper and Fiber-Based":
        print("🔥 Jet 2 → Paper bin")
    elif cls == "Metallic Materials":
        print("⚙️ Flap → Metal bin")
    elif cls == "Organic":
        print("⬇️ Drop → Organic bin")
    else:
        print("🚫 Reject line")


while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)[0]
    now = time.time()

    current_positions = []

    for box, cls_id, conf in zip(results.boxes.xyxy, results.boxes.cls, results.boxes.conf):

        
        if conf < 0.5:
            continue

        x1, y1, x2, y2 = box.tolist()
        cls = model.names[int(cls_id)]

        x_center = (x1 + x2) / 2
        y_center = (y1 + y2) / 2

        
        duplicate = False
        for px, py in last_positions:
            dist = math.hypot(x_center - px, y_center - py)
            if dist < MIN_DISTANCE:
                duplicate = True
                break

        if duplicate:
            continue

        
        current_positions.append((x_center, y_center))

        delay = max((SORT_LINE_X - x_center) / BELT_SPEED, 0)

        tracked_objects.append({
            "class": cls,
            "trigger_time": now + delay
        })

    last_positions = current_positions

    remaining = []
    for obj in tracked_objects:
        if now >= obj["trigger_time"]:
            trigger_action(obj["class"])
        else:
            remaining.append(obj)

    tracked_objects = remaining

    cv2.line(frame, (SORT_LINE_X, 0), (SORT_LINE_X, frame.shape[0]), (0,255,0), 2)

    annotated = results.plot()
    cv2.imshow("Tracking Demo", annotated)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()