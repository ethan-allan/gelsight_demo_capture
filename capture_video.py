
import cv2
import time
from collections import deque

"""
Real-time aligned GelSight video recorder
- No forced FPS
- Timestamp-based
- Encodes using measured FPS
"""

def record_video_realtime(
    filepath,
    duration_sec=10,
    device_index=1
):
    cap = cv2.VideoCapture(device_index, cv2.CAP_MSMF)  # video capture object

    if not cap.isOpened():
        raise RuntimeError("Could not open camera")

    # get dims
    width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))    
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    frames = []
    timestamps = []

    # warm-up
    for _ in range(30):
        cap.read()

    print("Recording in real time...")

    # logging
    start_time = time.perf_counter()

    # capture loop
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        now = time.perf_counter()
        elapsed = now - start_time

        if elapsed >= duration_sec:
            break

        frames.append(frame)
        timestamps.append(now)

    cap.release()
    print("Finished recording.")

    # ---- Compute real FPS ----
    if len(timestamps) < 2:
        raise RuntimeError("Not enough frames captured")

    total_time = timestamps[-1] - timestamps[0]
    real_fps = (len(timestamps) - 1) / total_time # compute mean FPS

    print(f"Captured {len(frames)} frames at ~{real_fps:.2f} FPS")

    # ---- Write video using real FPS ----
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(filepath, fourcc, real_fps, (width, height))

    for frame in frames:
        out.write(frame)

    out.release()
    print("Done")

if __name__ == '__main__':
    record_video_realtime('gelsight_realtime.mp4', duration_sec=10)

