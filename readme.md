
# GelSight Demo Capture

Minimal Python scripts to capture a single image or record a short MP4 from a GelSight (or any UVC) camera using OpenCV on Windows.

## What’s in this repo

- `capture_image.py`: captures one frame and writes it to disk.
- `capture_video.py`: records for `N` seconds, measures the *actual* capture FPS using timestamps, then encodes an MP4 using that measured FPS.

## Requirements

- Windows (these scripts use the Microsoft Media Foundation backend via `cv2.CAP_MSMF`)
- Python 3.8+
- OpenCV for Python:

```bash
pip install opencv-python
```

## Quick start

### Capture a single image

```bash
python capture_image.py
```

By default this writes `Hello.jpg` in the current working directory.

### Record a video

```bash
python capture_video.py
```

By default this writes `gelsight_realtime.mp4` and records for 10 seconds.

## Choosing the correct camera (device index)

OpenCV cameras are selected by an integer “device index” (commonly `0`, `1`, `2`, …).

- In `capture_video.py`, pass `device_index` to `record_video_realtime(...)`.
- In `capture_image.py`, the device index is currently hard-coded to `1`.

If you’re not sure which index is your GelSight, try this quick probe in a Python REPL:

```python
import cv2

for i in range(10):
	cap = cv2.VideoCapture(i, cv2.CAP_MSMF)
	ok = cap.isOpened()
	cap.release()
	print(i, ok)
```

Use the index that prints `True`.

## Notes / limitations

- `capture_video.py` stores frames in memory during recording, then writes the MP4 afterward. For long durations or high resolutions, RAM usage can grow quickly.
- The MP4 encoder is `mp4v` (via `cv2.VideoWriter_fourcc(*'mp4v')`). If your system can’t play the output, try a different FourCC/codec supported by your OpenCV build.

## Troubleshooting

- **“Could not open camera”**: try a different device index; close other apps that might be using the camera.
- **Black frame / wrong camera**: you likely selected the wrong index.
- **Slow capture / stutter**: reduce resolution in your camera settings/driver, or ensure adequate USB bandwidth.

