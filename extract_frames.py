import cv2
import os

video_path = "videos/video.mp4"
cap = cv2.VideoCapture(video_path)
fps = cap.get(cv2.CAP_PROP_FPS)
frame_interval = int(fps * 2)
count = 0
saved = 0

os.makedirs("frames", exist_ok=True)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    if count % frame_interval == 0:
        filename = f"frames/frame_{saved}.jpg"
        cv2.imwrite(filename, frame)
        saved += 1
    count += 1

cap.release()
print(f"Frames Extracted: {saved} frames saved")